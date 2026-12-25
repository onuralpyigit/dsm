# Canonical descriptor

What the operators mutate and the gate checks. `dsm/sources.py` writes it out as
source repositories; `dsm/production.py` rebuilds it from MDG's Model Setup Data
plus the endpoint contract extension.

```jsonc
{
  "nodes":  [{"id": "mc1", "cpu_cores": 8}],
  "topics": [{"id": "track", "criticality": "safety | mission | auxiliary",
              "schema": "Track", "fields": ["id", "time", "pos"]}],
  "apps":   [{"id": "track_fusion", "node": "mc1", "cores": 2, "core_mask": [2, 3],
              "uses": ["nav_lib"], "publishes": [<endpoint>], "subscribes": [<endpoint>]}],
  "libraries": [{"id": "nav_lib"}],
  "brokers": [...]            // generated for scale only; Model Setup Data has no brokers
}
// endpoint
{"topic": "track", "reliability": "BEST_EFFORT | RELIABLE",
 "durability": "VOLATILE | TRANSIENT_LOCAL | TRANSIENT | PERSISTENT",
 "partition": [""], "schema": "Track", "fields": ["id", "time", "pos"],
 // optional; milliseconds, DDS defaults when absent
 "deadline_ms": 50, "latency_budget_ms": 0, "liveliness": "AUTOMATIC", "lease_ms": 200}
```

| Rule | Entity | Data it needs |
|---|---|---|
| `ORPHAN_TOPIC` | topic | publish/subscribe relations |
| `CYCLE` | application (`members`) | publish/subscribe relations |
| `RXO_MISMATCH` | topic (`policies`) | endpoint QoS and partition |
| `PARTITION_MISMATCH` | topic | endpoint partition; a writer or a reader without a peer |
| `SCHEMA_MISMATCH`, `SCHEMA_FIELD_MISMATCH` | topic | endpoint type name, fields |
| `CPU_OVERALLOC`, `CORE_MASK_OVERLAP` | node | core count, demand, masks |

Severity follows `rubric.py`.
