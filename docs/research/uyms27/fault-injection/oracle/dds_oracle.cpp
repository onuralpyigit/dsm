// Independent oracle: asks a real DDS implementation (eProsima Fast DDS 3) which
// endpoints match. It shares no code with the gate or the operators.
//
// stdin, one endpoint per line (tab separated), endpoints of a case consecutive:
//   case  side(P|S)  rel(0|1)  dur(0..3)  partitions(comma list, "-"=default)
//   deadline_ms(-1=inf)  latency_budget_ms  liveliness(0..2)  lease_ms(-1=inf)  type
// stdout: case  endpoint_index  side  matched_count  incompatible_qos_count
#include <chrono>
#include <iostream>
#include <map>
#include <memory>
#include <sstream>
#include <string>
#include <thread>
#include <vector>
#include <unistd.h>
#include <fastdds/dds/domain/DomainParticipant.hpp>
#include <fastdds/dds/domain/DomainParticipantFactory.hpp>
#include <fastdds/dds/log/Log.hpp>
#include <fastdds/dds/publisher/DataWriter.hpp>
#include <fastdds/dds/publisher/Publisher.hpp>
#include <fastdds/dds/subscriber/DataReader.hpp>
#include <fastdds/dds/subscriber/Subscriber.hpp>
#include <fastdds/dds/topic/TopicDataType.hpp>
#include <fastdds/dds/topic/TypeSupport.hpp>
using namespace eprosima::fastdds::dds;
namespace rtps = eprosima::fastdds::rtps;

struct IntType : TopicDataType {
    explicit IntType(const std::string& n) { set_name(n); max_serialized_type_size = 8; is_compute_key_provided = false; }
    bool serialize(const void* const, rtps::SerializedPayload_t& p, DataRepresentationId_t) override { p.length = 8; return true; }
    bool deserialize(rtps::SerializedPayload_t&, void*) override { return true; }
    uint32_t calculate_serialized_size(const void* const, DataRepresentationId_t) override { return 8; }
    void* create_data() override { return new int(0); }
    void delete_data(void* d) override { delete static_cast<int*>(d); }
    bool compute_key(rtps::SerializedPayload_t&, rtps::InstanceHandle_t&, bool) override { return false; }
    bool compute_key(const void* const, rtps::InstanceHandle_t&, bool) override { return false; }
};
struct Ep { std::string cid; char side; int rel, dur; std::string parts; double dl, lb; int lk; double ls; std::string type; };

template <class T> void check(T* p, const char* what) { if (!p) { std::cerr << "cannot create " << what << "\n"; std::exit(3); } }
Duration_t ms(double v) { return v < 0 ? Duration_t(c_TimeInfinite) : Duration_t(static_cast<long double>(v / 1000.0)); }

static std::string db_file;  // fresh per process: Fast DDS creates its schema only in a new file
// TRANSIENT and PERSISTENT endpoints need the built-in persistence service and a unique GUID.
template <class Q> void persistence(Q& q, int dur) {
    static unsigned n = 0; if (dur < 2) return;
    ++n; std::ostringstream g; g << "77.72.69.74.65.72.5f.70.65.72.73.5f|";
    g << std::hex << (n >> 16 & 0xff) << "." << (n >> 8 & 0xff) << "." << (n & 0xff) << ".c0";
    auto& ps = q.properties().properties();
    ps.emplace_back("dds.persistence.plugin", "builtin.SQLITE3");
    ps.emplace_back("dds.persistence.sqlite3.filename", db_file);
    ps.emplace_back("dds.persistence.guid", g.str());
}
template <class Q> void fill(Q& q, const Ep& e) {
    persistence(q, e.dur);
    q.reliability().kind = e.rel ? RELIABLE_RELIABILITY_QOS : BEST_EFFORT_RELIABILITY_QOS;
    const DurabilityQosPolicyKind d[] = {VOLATILE_DURABILITY_QOS, TRANSIENT_LOCAL_DURABILITY_QOS, TRANSIENT_DURABILITY_QOS, PERSISTENT_DURABILITY_QOS};
    q.durability().kind = d[e.dur];
    q.deadline().period = ms(e.dl);
    q.latency_budget().duration = ms(e.lb);
    const LivelinessQosPolicyKind l[] = {AUTOMATIC_LIVELINESS_QOS, MANUAL_BY_PARTICIPANT_LIVELINESS_QOS, MANUAL_BY_TOPIC_LIVELINESS_QOS};
    q.liveliness().kind = l[e.lk];
    q.liveliness().lease_duration = ms(e.ls);
    if (e.ls >= 0) q.liveliness().announcement_period = ms(e.ls / 2);
}
template <class Q> void partition(Q& q, const std::string& s) {
    if (s == "-") return;
    std::stringstream ss(s); std::string x; std::vector<std::string> v;
    while (std::getline(ss, x, ',')) v.push_back(x);
    q.partition().names(v);
}

int main(int argc, char** argv) {
    const int domain = argc > 1 ? std::atoi(argv[1]) : 77;
    db_file = "/tmp/dds_oracle_" + std::to_string(getpid()) + ".db";
    Log::SetVerbosity(Log::Kind::Error);
    std::vector<std::vector<Ep>> cases; std::string line;
    while (std::getline(std::cin, line)) {
        std::stringstream ss(line); Ep e;
        ss >> e.cid >> e.side >> e.rel >> e.dur >> e.parts >> e.dl >> e.lb >> e.lk >> e.ls >> e.type;
        if (!ss) { std::cerr << "bad line: " << line << "\n"; return 2; }
        if (cases.empty() || cases.back()[0].cid != e.cid) cases.emplace_back();
        cases.back().push_back(e);
    }
    size_t width = 0; for (auto& c : cases) width = std::max(width, c.size());
    auto* f = DomainParticipantFactory::get_instance();
    std::vector<DomainParticipant*> dp;                  // endpoint i of every case lives in participant i
    for (size_t i = 0; i < width; ++i) { dp.push_back(f->create_participant(domain, PARTICIPANT_QOS_DEFAULT)); check(dp.back(), "participant"); }
    std::this_thread::sleep_for(std::chrono::seconds(2));

    const size_t batch = 50;
    for (size_t b = 0; b < cases.size(); b += batch) {
        struct Live { const Ep* e; size_t i; DataWriter* w; DataReader* r; Publisher* p; Subscriber* s; Topic* t; };
        std::vector<Live> live;
        for (size_t c = b; c < std::min(b + batch, cases.size()); ++c)
            for (size_t i = 0; i < cases[c].size(); ++i) {
                const Ep& e = cases[c][i]; Live L{&e, i, nullptr, nullptr, nullptr, nullptr, nullptr};
                TypeSupport ts(new IntType(e.type)); ts.register_type(dp[i]);
                L.t = dp[i]->create_topic("topic_" + e.cid, e.type, TOPIC_QOS_DEFAULT); check(L.t, "topic");
                if (e.side == 'P') {
                    PublisherQos pq; partition(pq, e.parts); L.p = dp[i]->create_publisher(pq); check(L.p, "publisher");
                    DataWriterQos q; fill(q, e); L.w = L.p->create_datawriter(L.t, q); check(L.w, "writer");
                } else {
                    SubscriberQos sq; partition(sq, e.parts); L.s = dp[i]->create_subscriber(sq); check(L.s, "subscriber");
                    DataReaderQos q; fill(q, e); L.r = L.s->create_datareader(L.t, q); check(L.r, "reader");
                }
                live.push_back(L);
            }
        std::vector<std::pair<int, int>> last, now;      // poll until stable for 1.5 s
        for (int quiet = 0; quiet < 6; ) {
            std::this_thread::sleep_for(std::chrono::milliseconds(250)); 
            if (now.empty()) now.resize(live.size());
            for (size_t k = 0; k < live.size(); ++k) {
                if (live[k].w) {
                    PublicationMatchedStatus m; OfferedIncompatibleQosStatus q;
                    live[k].w->get_publication_matched_status(m); live[k].w->get_offered_incompatible_qos_status(q);
                    now[k] = {m.current_count, q.total_count};
                } else {
                    SubscriptionMatchedStatus m; RequestedIncompatibleQosStatus q;
                    live[k].r->get_subscription_matched_status(m); live[k].r->get_requested_incompatible_qos_status(q);
                    now[k] = {m.current_count, q.total_count};
                }
            }
            quiet = (now == last) ? quiet + 1 : 0; last = now;
        }
        for (size_t k = 0; k < live.size(); ++k)
            std::cout << live[k].e->cid << '\t' << live[k].i << '\t' << live[k].e->side << '\t' << now[k].first << '\t' << now[k].second << '\n';
        std::cout.flush();
        for (auto& L : live) {
            if (L.w) { L.p->delete_datawriter(L.w); dp[L.i]->delete_publisher(L.p); }
            else { L.s->delete_datareader(L.r); dp[L.i]->delete_subscriber(L.s); }
            dp[L.i]->delete_topic(L.t);
        }
    }
    for (auto* p : dp) f->delete_participant(p);
    std::remove(db_file.c_str());
}
