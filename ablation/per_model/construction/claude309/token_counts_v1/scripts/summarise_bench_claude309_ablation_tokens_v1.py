#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/summarise_bench95_ablation_tokens_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/summarise_final91_ablation_tokens_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# PORTED 2026-10-28 from ablation_dataset/token_counts_v1/scripts/summarise_final56_ablation_tokens_v1.py onto the
# 309-task final_dataset ablation by port_token_scripts_bench_claude309.py; see PORT_LOG.json.
"""
Stage 12 -- category-level summaries, rankings and cross-tokenizer comparison.

Reads results/ablation_token_counts_long.jsonl and produces, for each of the
11 x 4 = 44 model-category combinations, the §20 statistics; the §21 main
table; the §22 ablated-totals table; the §23 per-model rankings; and the §24
cross-tokenizer comparison.

Aggregate reduction and mean per-task reduction are reported separately
because they are not the same quantity.

No model, benchmark program, test or evaluator is executed.
"""

import json
import os
import statistics
import sys
from collections import defaultdict
from pathlib import Path

OUT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309/token_counts_v1")
LONG = OUT / "results" / "ablation_token_counts_long.jsonl"
BASELINE_VALIDATION = OUT / "results" / "baseline_validation.csv"

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8_0"),
    ("gpt", "GPT-5.4-mini"),
    ("claude", "Claude Sonnet 4.6"),
    ("glm", "GLM-4.5-Air Q5_K_M"),
]
CATEGORY_LABEL = {
    1: "Import statements", 2: "Global declarations", 3: "Function/class signatures",
    4: "Conditional headers", 5: "Loop headers", 6: "I/O statements",
    7: "Return/control transfer", 8: "Assignment/expression", 9: "Comments",
    10: "Blank lines", 11: "Whitespace formatting",
}
# Stage 4 measured offset: masked.py total minus masked.py.rstrip() total.
NEWLINE_OFFSET = None  # bench_claude309: computed in main() from results/baseline_validation.csv (Stage 4 of this run)


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")


def main():
    rows = [json.loads(l) for l in LONG.read_text().splitlines() if l.strip()]
    # bench_claude309 ADAPTATION: the rstrip offset is measured by this run's Stage 4, not inherited.
    global NEWLINE_OFFSET
    import csv as _csv
    _bv = list(_csv.DictReader((OUT / "results" / "baseline_validation.csv").open()))
    NEWLINE_OFFSET = {m: sum(int(r[f"{m}_tokens"]) - int(r[f"{m}_tokens_rstrip"]) for r in _bv) for m, _ in MODELS}
    print("rstrip offset per model:", NEWLINE_OFFSET)
    assert len(rows) == 13596, len(rows)

    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["category_number"], row["model_family"])].append(row)

    baseline_total = {}
    for key, _ in MODELS:
        subset = [r for r in rows if r["model_family"] == key
                  and r["category_number"] == 1]
        baseline_total[key] = sum(r["baseline_token_count"] for r in subset)

    summary = {}
    for (number, model), subset in grouped.items():
        removed = [r["tokens_removed"] for r in subset]
        percents = [r["token_reduction_percent"] for r in subset]
        base_sum = sum(r["baseline_token_count"] for r in subset)
        abl_sum = sum(r["ablated_token_count"] for r in subset)
        summary[(number, model)] = {
            "tasks": len(subset),
            "sum_baseline_tokens": base_sum,
            "sum_ablated_tokens": abl_sum,
            "total_tokens_removed": base_sum - abl_sum,
            "aggregate_reduction_percent": 100.0 * (base_sum - abl_sum) / base_sum,
            "mean_tokens_removed": statistics.mean(removed),
            "median_tokens_removed": statistics.median(removed),
            "min_tokens_removed": min(removed),
            "max_tokens_removed": max(removed),
            "stdev_tokens_removed": statistics.stdev(removed),
            "mean_reduction_percent": statistics.mean(percents),
            "median_reduction_percent": statistics.median(percents),
            "min_reduction_percent": min(percents),
            "max_reduction_percent": max(percents),
            "stdev_reduction_percent": statistics.stdev(percents),
            "negative_reduction_tasks": sum(1 for r in subset
                                            if r["negative_token_reduction"]),
        }

    # ---- category_token_summary.csv -----------------------------------------
    cols = ["category_number", "category_name", "model_family", "model_label", "tasks",
            "sum_baseline_tokens", "sum_ablated_tokens", "total_tokens_removed",
            "aggregate_reduction_percent", "mean_tokens_removed", "median_tokens_removed",
            "min_tokens_removed", "max_tokens_removed", "stdev_tokens_removed",
            "mean_reduction_percent", "median_reduction_percent", "min_reduction_percent",
            "max_reduction_percent", "stdev_reduction_percent", "negative_reduction_tasks"]
    buffer = [",".join(cols)]
    for number in range(1, 12):
        for model, label in MODELS:
            s = summary[(number, model)]
            name = grouped[(number, model)][0]["category_name"]
            buffer.append(",".join([
                str(number), name, model, f'"{label}"', str(s["tasks"]),
                str(s["sum_baseline_tokens"]), str(s["sum_ablated_tokens"]),
                str(s["total_tokens_removed"]), f"{s['aggregate_reduction_percent']:.6f}",
                f"{s['mean_tokens_removed']:.6f}", f"{s['median_tokens_removed']:.6f}",
                str(s["min_tokens_removed"]), str(s["max_tokens_removed"]),
                f"{s['stdev_tokens_removed']:.6f}", f"{s['mean_reduction_percent']:.6f}",
                f"{s['median_reduction_percent']:.6f}", f"{s['min_reduction_percent']:.6f}",
                f"{s['max_reduction_percent']:.6f}", f"{s['stdev_reduction_percent']:.6f}",
                str(s["negative_reduction_tasks"])]))
    write_verified(OUT / "results" / "category_token_summary.csv", "\n".join(buffer) + "\n")

    # ---- rankings -----------------------------------------------------------
    rankings = {}
    for model, label in MODELS:
        ordered = sorted(range(1, 12),
                         key=lambda n: -summary[(n, model)]["aggregate_reduction_percent"])
        rankings[model] = [{
            "rank": i + 1, "category_number": n, "category": CATEGORY_LABEL[n],
            "aggregate_reduction_percent": round(
                summary[(n, model)]["aggregate_reduction_percent"], 4),
            "total_tokens_removed": summary[(n, model)]["total_tokens_removed"],
        } for i, n in enumerate(ordered)]

    cross = {}
    for number in range(1, 12):
        values = {m: summary[(number, m)]["aggregate_reduction_percent"] for m, _ in MODELS}
        cross[number] = {
            "category": CATEGORY_LABEL[number],
            "per_model_percent": {m: round(v, 4) for m, v in values.items()},
            "min_percent": round(min(values.values()), 4),
            "max_percent": round(max(values.values()), 4),
            "range_percent": round(max(values.values()) - min(values.values()), 4),
            "rank_by_model": {m: next(r["rank"] for r in rankings[m]
                                      if r["category_number"] == number)
                              for m, _ in MODELS},
        }

    write_verified(OUT / "results" / "category_rankings.json", json.dumps({
        "baseline_totals": {m: baseline_total[m] for m, _ in MODELS},
        "rankings": rankings,
        "cross_tokenizer": cross,
        "note": ("Absolute counts are model-specific and not interchangeable. "
                 "Rankings are within-model comparisons of baseline against ablation."),
    }, indent=2) + "\n")

    # ---- printed tables ------------------------------------------------------
    out = []
    out.append("=" * 110)
    out.append("STAGE 12 -- CATEGORY-LEVEL TOKEN SUMMARIES")
    out.append("=" * 110)
    out.append("")
    out.append("BASELINE DENOMINATORS (309 programs, masked.py as stored)")
    for model, label in MODELS:
        out.append(f"  {label:<26} {baseline_total[model]:>7}")
    out.append("")
    out.append("MAIN TABLE -- tokens removed and AGGREGATE reduction percentage")
    header = f"{'Category':<28}"
    for _, label in MODELS:
        header += f"{label.split()[0]:>12}{'%':>8}"
    out.append(header)
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for model, _ in MODELS:
            s = summary[(number, model)]
            line += f"{s['total_tokens_removed']:>12}{s['aggregate_reduction_percent']:>8.2f}"
        out.append(line)
    out.append("")
    out.append("ABLATED TOKEN TOTALS")
    line = f"{'Category':<28}"
    for _, label in MODELS:
        line += f"{label.split()[0]:>14}"
    out.append(line)
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for model, _ in MODELS:
            line += f"{summary[(number, model)]['sum_ablated_tokens']:>14}"
        out.append(line)
    out.append("")
    out.append("AGGREGATE vs MEAN PER-TASK REDUCTION (they are not the same quantity)")
    out.append(f"{'Category':<28}" + "".join(
        f"{m.split()[0][:6]:>9}{'agg':>7}{'mean':>7}" for _, m in MODELS))
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for model, _ in MODELS:
            s = summary[(number, model)]
            line += f"{'':>9}{s['aggregate_reduction_percent']:>7.2f}{s['mean_reduction_percent']:>7.2f}"
        out.append(line)
    out.append("")
    out.append("CATEGORY RANKINGS BY AGGREGATE REDUCTION")
    for model, label in MODELS:
        out.append(f"  {label}")
        for entry in rankings[model]:
            out.append(f"    {entry['rank']:>2}. {entry['category']:<28}"
                       f"{entry['aggregate_reduction_percent']:>7.2f}%"
                       f"{entry['total_tokens_removed']:>9} tokens")
    out.append("")
    out.append("CROSS-TOKENIZER COMPARISON (descriptive; do not average across tokenizers)")
    out.append(f"{'Category':<28}{'min %':>8}{'max %':>8}{'range':>8}   ranks q/g/c/l")
    for number in range(1, 12):
        c = cross[number]
        ranks = "/".join(str(c["rank_by_model"][m]) for m, _ in MODELS)
        out.append(f"{c['category']:<28}{c['min_percent']:>8.2f}{c['max_percent']:>8.2f}"
                   f"{c['range_percent']:>8.2f}   {ranks}")
    out.append("")
    out.append("TRAILING-NEWLINE OFFSET AS A SHARE OF EACH CATEGORY'S MEASURED REDUCTION")
    out.append("masked.py is the baseline per the principal investigator's ruling; the ablated")
    out.append("files descend from masked.py.rstrip(), so a fixed offset is present in every")
    out.append("category. Stage 4 measured it: qwen/gpt/glm 52 tokens, claude 118.")
    out.append(f"{'Category':<28}" + "".join(f"{m.split()[0][:8]:>10}" for _, m in MODELS))
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for model, _ in MODELS:
            share = 100.0 * NEWLINE_OFFSET[model] / summary[(number, model)]["total_tokens_removed"]
            line += f"{share:>9.1f}%"
        out.append(line)
    out.append("")
    out.append("model generations executed = false | benchmark programs executed = false")
    out.append("tests executed = false | evaluators executed = false")
    out.append("=" * 110)

    text = "\n".join(out) + "\n"
    write_verified(OUT / "reports" / "category_summary_tables.txt", text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
