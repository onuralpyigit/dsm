#!/usr/bin/env python3
"""Turn the files under out/ into the paper's table rows (out/tab_*.tex) and out/macros.tex."""
from __future__ import annotations

import csv
import json
import math
import statistics as st
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"
VIEWS = ("msd", "topic-max", "full")
FAULTS = [  # operator, Turkish name, extra data the full detection needs beyond the Model Setup Data
    ("orphan_no_subscribers", "Abonesiz konu", "--"),
    ("orphan_no_publishers", "Yayıncısız konu", "--"),
    ("dependency_cycle", "Bağımlılık döngüsü", "--"),
    ("schema_name_mismatch", "Mesaj tipi adı uyuşmazlığı", "uç noktanın tip adı"),
    ("core_overalloc", "Çekirdek kapasitesi aşımı", "çekirdek talebi"),
    ("durability_downgrade", "Dayanıklılık düşürme", "uç nokta QoS'u"),
    ("reliability_downgrade", "Güvenilirlik düşürme", "uç nokta QoS'u"),
    ("partition_split", "Abonenin bölmesi ayrışmış", "uç nokta bölmesi"),
    ("redundant_partition_split", "Yedek yazıcının bölmesi ayrışmış", "uç nokta bölmesi"),
    ("redundant_writer_downgrade", "Yedek yazıcıda QoS düşürme", "uç nokta QoS'u"),
    ("deadline_violation", r"\texttt{DEADLINE} ihlali", "uç nokta QoS'u"),
    ("liveliness_weakened", r"\texttt{LIVELINESS} zayıflatma", "uç nokta QoS'u"),
    ("field_schema_mismatch", "Mesaj alanı uyuşmazlığı", "uç noktanın mesaj alanları"),
    ("core_mask_overlap", "Çekirdek maskesi çakışması", "çekirdek maskeleri"),
]
PROFILES = [("msa", "Deniz karakol uçağı"), ("coastal", "Kıyı gözetleme"), ("usv", "İnsansız deniz aracı"),
            ("amphib", "Amfibi gemi"), ("corvette", "Korvet")]
ACQ = [("inaccessible", "Depoya erişilemiyor"), ("no_manifest", "Manifest dosyası eksik"),
       ("malformed_manifest", "Manifest dosyası bozuk")]


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p, den = k / n, 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, mid - half), min(1.0, mid + half)


def tr(x: float, d: int = 1) -> str:
    s = f"{x:.{d}f}".replace(".", ",")
    return s[:-2] if s.endswith(",0") else s


def num(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def load(name):
    rows = list(csv.DictReader(open(OUT / name)))
    for r in rows:
        for k, v in r.items():
            if v.lstrip("-").isdigit() and k not in ("config", "profile"):
                r[k] = int(v)
    return rows


def cnt(rs, f) -> int:
    return sum(bool(f(r)) for r in rs)


def main() -> None:
    rows = load("results.csv")
    by = defaultdict(list)
    for r in rows:
        by[r["kind"], r["operator"], r["view"]].append(r)
    kind = lambda *ks: [r for r in rows if r["kind"] in ks]  # noqa: E731
    hit = lambda rs: cnt(rs, lambda r: r["matched"])  # noqa: E731
    pct = lambda k, n: tr(100 * k / n)  # noqa: E731

    faults = {v: [r for r in kind("fault") if r["view"] == v] for v in (*VIEWS, "topic-min")}
    ok = {v: [r for r in kind("clean", "benign") if r["view"] == v] for v in faults}
    n = len(faults["full"])
    body = [f"{name} & {len(by['fault', op, 'full'])} & "
            + " & ".join(pct(hit(by["fault", op, v]), len(by["fault", op, v])) for v in VIEWS) + f" & {why} \\\\"
            for op, name, why in FAULTS]
    body += [r"\midrule",
             f"\\textbf{{Tüm hatalar}} & {num(n)} & " + " & ".join(pct(hit(faults[v]), n) for v in VIEWS) + r" & \\",
             f"Yanlış alarm (temiz + zararsız) & {num(len(ok['full']))} & "
             + " & ".join(pct(cnt(ok[v], lambda r: r["n_viol"]), len(ok[v])) for v in VIEWS) + r" & \\"]
    (OUT / "tab_detection.tex").write_text("\n".join(body) + "\n")

    acq = load("acquisition.csv")
    body = []
    for f, name in ACQ:
        cells = []
        for share in ("0", "0.05", "0.1"):
            rs = [r for r in acq if r["fault"] == f and str(r["share"]) == share]
            cells.append(f"{st.median(r['n_viol'] for r in rs):.0f}")
        rs = [r for r in acq if r["fault"] == f]
        body.append(f"{name} & {pct(sum(r['recorded'] for r in rs), sum(r['hit'] for r in rs))} & " + " & ".join(cells) + r" \\")
    (OUT / "tab_acquisition.tex").write_text("\n".join(body) + "\n")

    tim, body = json.load(open(OUT / "timing.json")), []
    for p, name in PROFILES:
        t = tim[p]
        s = t["scale"]
        clone = t["phases_s"]["clone"] + t["phases_s"]["system"] + t["phases_s"]["ansible"]
        body.append(f"{name} & {s['apps']} & {num(s['topics'])} & {s['nodes']} & {num(int(round(st.mean(t['e']), -2)))} & "
                    f"{tr(clone, 2)} & {tr(t['prod_s'] - clone, 2)} & {tr(t['prod_s'], 2)} & {t['gate_ms']:.0f} ({t['gate_p95_ms']:.0f}) \\\\")
    (OUT / "tab_timing.tex").write_text("\n".join(body) + "\n")

    clean_min = by["clean", "clean", "topic-min"]
    debt_abs, debt_delta, new = kind("absolute_benign"), kind("delta_benign"), kind("delta_new")
    s12, s3 = [r for r in new if r["exp_block"]], [r for r in new if not r["exp_block"]]
    fs3 = [r for r in faults["full"] if not r["exp_block"]]
    fs12 = [r for r in faults["full"] if r["exp_block"]]
    o = json.load(open(OUT / "oracle_summary.json"))
    msd_hit = [r for r in faults["msd"] if r["matched"]]
    rec = [r for r in acq if r["fault"] == "malformed_manifest"]
    prod, gate = [t["prod_s"] for t in tim.values()], [t["gate_ms"] for t in tim.values()]
    clone_share = [100 * t["phases_s"]["clone"] / t["prod_s"] for t in tim.values()]
    macros = {
        "FIconfigs": len({r["config"] for r in rows}), "FIfaults": num(n), "FIfullHit": num(hit(faults["full"])),
        "FIperOp": max(len(by["fault", op, "full"]) for op, *_ in FAULTS),
        "FIfullLo": tr(100 * wilson(hit(faults["full"]), n)[0]),
        "FIextra": cnt(faults["full"], lambda r: r["n_extra"]),
        "FImsd": pct(hit(faults["msd"]), n), "FItop": pct(hit(faults["topic-max"]), n),
        "FImsdMissBlock": num(cnt(faults["msd"], lambda r: r["exp_block"] and not r["exit_code"])),
        "FItopMissBlock": num(cnt(faults["topic-max"], lambda r: r["exp_block"] and not r["exit_code"])),
        "FIblockN": num(len(fs12)), "FIblocked": num(cnt(fs12, lambda r: r["exit_code"] == 1)),
        "FIwarnN": num(len(fs3)), "FIwarnBlocked": cnt(fs3, lambda r: r["exit_code"] == 1),
        "FIwarnShare": pct(len(fs3), n),
        "FImsdHitN": num(len(msd_hit)), "FImsdSevOk": num(cnt(msd_hit, lambda r: r["sev_ok"])),
        "FImsdSevShare": pct(cnt(msd_hit, lambda r: r["sev_ok"]), len(msd_hit)),
        "FImsdDecision": pct(cnt(msd_hit, lambda r: r["exp_block"] == r["exit_code"]), len(msd_hit)),
        "FImsdAuxN": cnt(msd_hit, lambda r: not r["exp_block"]),
        "FImsdAuxStop": cnt(msd_hit, lambda r: not r["exp_block"] and r["exit_code"]),
        "FImsdPassed": cnt(msd_hit, lambda r: r["exp_block"] and not r["exit_code"]),
        "FIvalid": num(len(ok["full"])), "FIfp": cnt(ok["full"], lambda r: r["n_viol"]),
        "FIfpHi": tr(100 * wilson(cnt(ok["full"], lambda r: r["n_viol"]), len(ok["full"]))[1], 2),
        "FIminClean": cnt(clean_min, lambda r: r["n_viol"]), "FIminMedian": f"{st.median(r['n_viol'] for r in clean_min):.0f}",
        "FIdebtN": len(debt_abs), "FIdebtAbs": cnt(debt_abs, lambda r: r["exit_code"] == 1),
        "FIdebtDelta": cnt(debt_delta, lambda r: r["exit_code"] == 1), "FIdeltaN": len(debt_delta),
        "FInewBlockN": len(s12), "FInewBlock": cnt(s12, lambda r: r["exit_code"] == 1),
        "FInewWarnN": len(s3), "FInewWarn": cnt(s3, lambda r: r["exit_code"] == 1),
        "ACruns": num(len(acq)), "ACstopped": num(cnt(acq, lambda r: r["exit_code"] == 1)), "ACbadN": len(rec), "ACbadUnits": num(sum(r["hit"] for r in rec)),
        "ORpairs": num(o["pairs"]), "ORpairsAgree": num(o["pairs"] - sum(o["pairs_disagree"].values())),
        "ORpairsDiff": sum(o["pairs_disagree"].values()),
        "ORtopics": num(o["topics"]), "ORtopicsAgree": num(o["topics_agree"]),
        "ORtopicsDiff": o["topics"] - o["topics_agree"], "ORisolated": num(o["topics_isolated"]),
        "ORpart": o["partition_only"], "ORpartSilent": o["partition_only"] - o["partition_with_status_event"],
        "TMprodMin": tr(min(prod)), "TMprodMax": tr(max(prod)), "TMgateMin": f"{min(gate):.0f}", "TMgateMax": f"{max(gate):.0f}",
        "TMratio": f"{min(1000 * a / b for a, b in zip(prod, gate)):.0f}",
        "TMratioMax": f"{max(1000 * a / b for a, b in zip(prod, gate)):.0f}",
        "TMcloneMin": f"{min(clone_share):.0f}", "TMcloneMax": f"{max(clone_share):.0f}",
    }
    en = lambda x: x.translate(str.maketrans(",.", ".,"))  # noqa: E731
    macros |= {f"{k}EN": en(macros[k]) for k in ("FIfaults", "FImsd", "FItop", "FIvalid")}
    (OUT / "macros.tex").write_text("".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items()))
    print(json.dumps(macros, indent=1, ensure_ascii=False))
    for t in ("detection", "acquisition"):
        print((OUT / f"tab_{t}.tex").read_text())


if __name__ == "__main__":
    main()
