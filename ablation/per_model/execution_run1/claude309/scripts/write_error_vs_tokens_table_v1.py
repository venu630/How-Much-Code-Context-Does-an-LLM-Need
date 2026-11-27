#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/write_error_vs_tokens_table_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/write_error_vs_tokens_table_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/write_error_vs_tokens_table_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Combined error-and-token table for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/write_error_vs_tokens_table_v1.py
  derived : write_ablation_execution_report_v1.py (same reporting convention)
  changes : emits one standalone table only.

Reproduces the main ablation-error table and adds, per model, the share of the
model-visible token budget that the category accounts for. Error figures come
from this experiment; token figures are read verbatim from the completed
token-count experiment. Neither is recomputed.

Emitted as a standalone section file so it can be \\input at the end of
main.tex. No number is typed by hand; regenerate rather than editing.

Makes no model calls and executes nothing.
"""

import argparse
import csv
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

SHORT = {"qwen": "Qwen", "claude": "Claude", "gpt": "GPT", "glm": "GLM"}


def tex_escape(text):
    for a, b in [("_", r"\_"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#")]:
        text = text.replace(a, b)
    return text


def main():
    argparse.ArgumentParser(description="Combined error/token table.").parse_args()

    config = ak.load_config(ak.MODEL_FAMILIES[0])
    results_dir = Path(config["output"]["results_dir"])
    reports_dir = Path(config["output"]["reports_dir"])
    reports_dir.mkdir(parents=True, exist_ok=True)

    categories = ak.categories(config)

    with (results_dir / "token_reduction_vs_error.csv").open() as handle:
        joined = {(r["model_family"], r["ablation_variant"]): r
                  for r in csv.DictReader(handle)}

    with (results_dir / "model_comparison.csv").open() as handle:
        overall = {r["model_family"]: r for r in csv.DictReader(handle)}

    if len(joined) != 44:
        raise RuntimeError(f"expected 44 joined rows, got {len(joined)}")

    labels = {}

    with (results_dir / "category_accuracy_summary.csv").open() as handle:
        for row in csv.DictReader(handle):
            labels[row["ablation_variant"]] = row["category"]

    T = []
    B = T.append

    B("% " + "=" * 75)
    B("% ablation_error_vs_tokens_table.tex")
    B("%")
    B("% Standalone table: ablation-induced error by category and model, with")
    B("% the share of the model-visible token budget each category accounts")
    B("% for. Error figures come from the four-model ablation execution; token")
    B("% figures are read verbatim from the token-count experiment.")
    B("%")
    B("% Required packages (already present in main.tex):")
    B("%   \\usepackage{booktabs}")
    B("%")
    B("% Every figure is computed from the stored artifacts under")
    B("% dont_archive/ablation_dataset/. Regenerate rather than editing")
    B("% numbers by hand.")
    B("% " + "=" * 75)
    B("")
    B("\\begin{table}[htbp]")
    B("\\centering")
    B("\\caption{Ablation-induced error and token cost by category and model.")
    B("Baseline is $309/309$ in every cell, so the error equals the accuracy drop")
    B("in percentage points. Tok\\% is the share of that model's visible token")
    B("budget the category accounts for, measured on the ablated Python source")
    B("only. Token shares are per category and do not aggregate, so the overall")
    B("row reports accuracy alone.}")
    B("\\label{tab:ablation-error-vs-tokens}")
    B("\\footnotesize")
    B("\\setlength{\\tabcolsep}{3.2pt}")
    B("\\begin{tabular}{l rrr rrr rrr rrr}")
    B("\\toprule")
    B(" & \\multicolumn{3}{c}{Qwen} & \\multicolumn{3}{c}{Claude}")
    B(" & \\multicolumn{3}{c}{GPT} & \\multicolumn{3}{c}{GLM} \\\\")
    B("\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}"
      "\\cmidrule(lr){11-13}")
    B("Category")
    B(" & /309 & Err\\% & Tok\\%"
      " & /309 & Err\\% & Tok\\%"
      " & /309 & Err\\% & Tok\\%"
      " & /309 & Err\\% & Tok\\% \\\\")
    B("\\midrule")

    for category in categories:
        parts = []

        for family in ak.MODEL_FAMILIES:
            row = joined[(family, category)]
            parts.append(
                f"{row['correct_of_56']} & "
                f"{float(row['ablation_error_percent']):.2f} & "
                f"{float(row['token_reduction_percent']):.2f}"
            )

        B(f"{tex_escape(labels[category])} & " + " & ".join(parts) + " \\\\")

    B("\\midrule")
    parts = []

    for family in ak.MODEL_FAMILIES:
        row = overall[family]
        parts.append(
            f"{row['fully_correct']} & "
            f"{100.0 - float(row['overall_accuracy_percent']):.2f} & "
            "--"
        )

    B("Overall (/3399) & " + " & ".join(parts) + " \\\\")
    B("\\bottomrule")
    B("\\end{tabular}")
    B("\\end{table}")

    out_path = reports_dir / "ablation_error_vs_tokens_table.tex"
    out_path.write_text("\n".join(T) + "\n", encoding="utf-8")

    # console preview
    print(f"{'Category':<26}" + "".join(
        f"{SHORT[f]:>18}" for f in ak.MODEL_FAMILIES))
    print(f"{'':<26}" + "".join(
        f"{'/309':>6}{'Err%':>6}{'Tok%':>6}" for _ in ak.MODEL_FAMILIES))

    for category in categories:
        line = f"{labels[category]:<26}"
        for family in ak.MODEL_FAMILIES:
            row = joined[(family, category)]
            line += (f"{row['correct_of_56']:>6}"
                     f"{float(row['ablation_error_percent']):>6.2f}"
                     f"{float(row['token_reduction_percent']):>6.2f}")
        print(line)

    line = f"{'Overall (/3399)':<26}"

    for family in ak.MODEL_FAMILIES:
        row = overall[family]
        line += (f"{row['fully_correct']:>6}"
                 f"{100.0 - float(row['overall_accuracy_percent']):>6.2f}"
                 f"{'--':>6}")

    print(line)
    print()
    print("output:", out_path)

    return 0


if __name__ == "__main__":
    sys.exit(main())
