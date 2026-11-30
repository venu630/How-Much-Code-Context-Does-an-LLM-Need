# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
import json, sys, statistics as st, glob
from pathlib import Path
N = Path(__file__).resolve().parents[1]
rows = [json.loads(l) for p in glob.glob(str(N / "compression/compression_log_*.jsonl")) for l in open(p) if l.strip()]
print("units", len(rows), "configs", len({r["config"] for r in rows}))
print("mask_reinserted", sum(1 for r in rows if r.get("mask_reinserted")), "mask_missing", sum(1 for r in rows if not r.get("mask_present", True)))
print("enc headers lost", sum(r["enc_total"] - r["enc_kept"] for r in rows), "of", sum(r["enc_total"] for r in rows))
print("seconds total %.0f mean %.2f" % (sum(r["compression_seconds"] for r in rows), st.mean(r["compression_seconds"] for r in rows)))
by = {}
for r in rows: by.setdefault(r["config"], []).append(r)
print("%-18s %5s %7s %9s %9s %8s" % ("config", "n", "rate", "keep_mean", "keep_sd", "sec"))
for c, rs in sorted(by.items()):
    ks = [r["measured_keep_scorer"] for r in rs]
    print("%-18s %5d %7.4f %9.4f %9.4f %8.2f" % (c, len(rs), rs[0]["requested_rate"], st.mean(ks), st.pstdev(ks), st.mean(r["compression_seconds"] for r in rs)))
