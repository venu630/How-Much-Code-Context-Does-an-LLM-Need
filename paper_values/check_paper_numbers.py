#!/usr/bin/env python3
"""Recompute the numbers quoted in the paper from the files of this repository and list them next to the
printed values. No model is called.

Run from the repository root, after build_paper_values.py:

    python paper_values/build_paper_values.py
    python paper_values/check_paper_numbers.py

Writes paper_values/paper_numbers.csv (one row per quoted number: where it appears, the printed value, the value
computed here, the files it comes from), section83_beta_selection.csv and section84_longcodezip_pairs.csv.
"""
import csv
import itertools
import json
import os
import re
import statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper_values")
csv.field_size_limit(10 ** 9)
FAMS = ["qwen", "claude", "gpt", "glm"]
LABEL = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
FAMN = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
N_OWN = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
NAME = {"01": "Imports", "02": "Globals", "03": "Signatures", "04": "Conditionals", "05": "Loops", "06": "I/O",
        "07": "Control", "08": "Operations", "09": "Comments", "10": "Blanks", "11": "Whitespace"}
IDS = sorted(NAME)
BETAS = ["0", "0.4", "0.6", "0.8", "1"]
LEDGER = []


def p(*parts):
    return os.path.join(ROOT, *parts)


def read(*parts):
    with open(p(*parts), newline="") as fh:
        return list(csv.DictReader(fh))


def load(*parts):
    with open(p(*parts)) as fh:
        return json.load(fh)


def F(r, k):
    return float(r[k])


def add(where, item, paper, value, source):
    """paper and value are strings formatted the way the paper prints them."""
    LEDGER.append({"paper_location": where, "quantity": item, "paper_value": str(paper), "repository_value": str(value),
                   "agrees": "yes" if str(paper) == str(value) else "no", "source": source})


def join(vals, fmt="%s"):
    return ", ".join(fmt % v for v in vals)


# =========================================================================================================
# Section 4.1: benchmark construction (Figure 2)
# =========================================================================================================
REP = ("dataset_pipeline", "corpus_filtering_and_masking", "reports")
s1, s2, s3 = load(*REP, "stage01_raw_scan_report.json"), load(*REP, "stage02_loc_filter_report.json"), load(*REP, "stage03_primary_selection_report.json")
s4, s5, s6 = load(*REP, "stage04_category_report.json"), load(*REP, "stage05_mask_candidate_report.json"), load(*REP, "stage06_mask_selection_report.json")
s7 = load(*REP, "stage07_construction_report.json")
src = "dataset_pipeline/corpus_filtering_and_masking/reports/"
add("Sec. 4.1.1, Fig. 2", "Python files in CodeNet", "3,286,314", "{:,}".format(s1["total_python_files_scanned"]), src + "stage01")
add("Sec. 4.1.1, Fig. 2", "syntactically valid", "3,160,467", "{:,}".format(s1["ast_parse_ok"]), src + "stage01")
add("Sec. 4.1.1, Fig. 2", "100 to 500 lines", "31,602", "{:,}".format(s2["count_after_loc_filter"]), src + "stage02")
add("Sec. 4.1.1, Fig. 2", "all eleven strategies apply", "20,049", "{:,}".format(s4["pass_under_BOTH_definitions"]), src + "stage04")
add("Sec. 4.1.1, Fig. 2", "valid 10-20 line mask", "13,272", "{:,}".format(s5["programs_with_at_least_one_candidate"]), src + "stage05")
add("Sec. 4.1.1, Fig. 2", "strategies survive masking", "13,041", "{:,}".format(s5["programs_with_at_least_one_category_preserving_candidate"]), src + "stage05")
add("Sec. 4.1.1, Fig. 2", "one mask, exact reconstruction", "13,041", "{:,}".format(s7["reconstruction_success"]), src + "stage07")
add("Sec. 4.1.1, Fig. 2", "11 strategies in masked.py", "13,041", "{:,}".format(s7["tasks_passing_masked_reaudit"]), src + "stage07")
add("Sec. 4.1.1, Fig. 2", "one source per problem", "1,212", "{:,}".format(s3["count_after_one_problem_selection"]), src + "stage03")
sel, pool = s6["node_distribution_selected"], s6["node_distribution_candidate_pool"]
n_sel, n_pool = sum(sel.values()), sum(pool.values())
add("Sec. 4.1.1", "selected masks by type If / For / While (%)", "33.2, 33.7, 33.2",
    join([100.0 * sel[k] / n_sel for k in ("If", "For", "While")], "%.1f"), src + "stage06")
add("Sec. 4.1.1", "While share of the candidates (%)", "21.9", "%.1f" % (100.0 * pool["While"] / n_pool), src + "stage06")
ps, pp_ = s6["position_distribution_selected"], s6["position_distribution_candidate_pool"]
add("Sec. 4.1.1", "first-third masks, candidates -> selected (%)", "14.4, 24.9",
    "%.1f, %.1f" % (100.0 * pp_["first_third"] / sum(pp_.values()), 100.0 * ps["first_third"] / sum(ps.values())), src + "stage06")
nd = s3["node_distribution_selected"]
add("Sec. 4.1.1", "pool of 1,212: If / For / While", "403, 405, 404", join([nd[k] for k in ("If", "For", "While")]), src + "stage03")

tabs = load("dataset_pipeline", "results", "final588_tables.json")
fun = tabs["funnel"]
fail_env = sum(v for k, v in fun.items() if "fails in the execution environment" in k)
unreach = next(v for k, v in fun.items() if "never executed" in k)
bad_gen = next(v for k, v in fun.items() if "<80%" in k)
few = next(v for k, v in fun.items() if "fewer than 200" in k)
src = "dataset_pipeline/results/final588_tables.json"
add("Sec. 4.1.2, Fig. 2", "excluded: no input executes the mask / fail to run / generator fails / fewer than 200 inputs",
    "526, 86, 4, 8", join([unreach, fail_env, bad_gen, few]), src)
add("Fig. 2", "mask coverage verified / runs / accepted generator / 200 covering inputs", "686, 600, 596, 588",
    join([1212 - unreach, 1212 - unreach - fail_env, 1212 - unreach - fail_env - bad_gen, tabs["n_bench"]]), src)
mu = tabs["mutation"]
add("Sec. 4.1.2", "mutants generated / detected", "15,069, 12,793", "{:,}, {:,}".format(mu["mutants_total"], mu["killed_total"]), src)
add("Sec. 4.1.2", "mean mutation score (%)", "84.6", "%.1f" % (100 * mu["score_mean"]), src)
add("Sec. 4.1.2", "problems whose last-detected mutant needs input 100 or later", "46", mu["tasks_max_first_kill_ge100"], src)
comp = tabs["composition_bench"]
add("Sec. 4.1.2", "benchmark: If / For / While masks", "215, 216, 157", join([comp["node_type"][k] for k in ("If", "For", "While")]), src)
add("Sec. 4.1.2", "test inputs in the benchmark", "117,600", "{:,}".format(tabs["n_bench"] * 200), src)

dn = load("dead_regions", "analysis", "text_numbers.json")
dsum = load("dead_regions", "results", "dead_regions_summary.json")
add("Sec. 4.1.2", "never-executed masks inside a function or method that is never called", "515 of 526 (97.9%)",
    "%d of %d (%.1f%%)" % (dn["nA"], dsum["n"], 100.0 * dn["nA"] / dsum["n"]), "dead_regions/analysis/text_numbers.json")
add("Sec. 4.1.2", "remaining: after termination / branch never taken / Numba-compiled", "3, 4, 4", join([dn["nB"], dn["nC"], dn["nE"]]),
    "dead_regions/analysis/text_numbers.json, results/refinements.json")
sc = load("dead_regions", "results", "set_comparison.json")
add("Sec. 10.3", "inside function bodies: excluded vs retained (%)", "83, 48",
    "%.0f, %.0f" % (100.0 * sc["dead526"]["parent_node_type"]["FunctionDef"] / 526, 100.0 * sc["bench588"]["parent_node_type"]["FunctionDef"] / 588),
    "dead_regions/results/set_comparison.json")
add("Sec. 10.3", "While masks: excluded vs retained (%)", "39, 27",
    "%.0f, %.0f" % (100.0 * sc["dead526"]["node_type"]["While"] / 526, 100.0 * sc["bench588"]["node_type"]["While"] / 588),
    "dead_regions/results/set_comparison.json")

# =========================================================================================================
# Section 4.4: Table 2
# =========================================================================================================
jd, cross = tabs["judge"], tabs["cross"]
T2 = {"claude": "309 52.6 107 107 95 108 69 132", "qwen": "205 34.9 77 67 61 83 41 81", "gpt": "200 34.0 72 69 59 73 46 81",
      "glm": "161 27.4 54 55 52 67 32 62"}
table2 = []
for f in ("claude", "qwen", "gpt", "glm"):
    j = jd[f]
    vals = [j["correct"], "%.1f" % j["acc"]] + [j["by_node_type"][k][0] for k in ("If", "For", "While")] + \
           [j["by_position"][k][0] for k in ("first_third", "middle_third", "last_third")]
    add("Table 2", "%s: correct, accuracy, If, For, While, first, middle, last" % LABEL[f], T2[f], " ".join(str(v) for v in vals), src)
    row = {"model": LABEL[f], "correct": j["correct"], "accuracy_percent": "%.1f" % j["acc"]}
    for k, lab in (("If", "if"), ("For", "for"), ("While", "while")):
        c, n = j["by_node_type"][k]
        row["%s_correct" % lab], row["%s_of" % lab], row["%s_percent" % lab] = c, n, "%.1f" % (100.0 * c / n)
    for k, lab in (("first_third", "first"), ("middle_third", "mid"), ("last_third", "last")):
        c, n = j["by_position"][k]
        row["%s_correct" % lab], row["%s_of" % lab], row["%s_percent" % lab] = c, n, "%.1f" % (100.0 * c / n)
    table2.append(row)
with open(os.path.join(OUT, "table2_baseline_accuracy.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(table2[0].keys()))
    w.writeheader()
    w.writerows(table2)
bench = set(re.split(r"[\s,]+", open(p("dataset_pipeline", "results", "bench588_pids.txt")).read().strip()))
at5 = {}
for f in FAMS:
    n5 = n200 = 0
    with open(p("baseline_results", "results", "judge_%s.jsonl" % f)) as fh:
        for line in fh:
            d = json.loads(line)
            if d["problem_id"] not in bench:
                continue
            n5 += 1 if d["verdict_at_k"]["5"] else 0
            n200 += 1 if d["verdict_at_k"]["200"] else 0
    at5[f] = n5 - n200
add("Sec. 4.4", "incorrect completions the first five inputs accept: Claude, Qwen, GPT, GLM", "35, 30, 30, 27",
    join([at5[f] for f in ("claude", "qwen", "gpt", "glm")]), "baseline_results/results/judge_<family>.jsonl (verdict_at_k)")
add("Sec. 2.3", "the same, all four models", "122", sum(at5.values()), "baseline_results/results/judge_<family>.jsonl")
add("Sec. 4.4", "solved by at least one model / by none / by all four", "348, 240, 95", join([cross["union"], cross["none"], cross["all_four"]]), src)
add("Sec. 4.4", "common-solved set: If / For / While", "32, 34, 29", join([cross["all_four_by_node_type"][k] for k in ("If", "For", "While")]), src)

# =========================================================================================================
# Section 5: Table 4 and what the text derives from it
# =========================================================================================================
t4 = read("paper_values", "table4_single_strategy.csv")
ID_OF = {v: k for k, v in NAME.items()}
FAM_OF = {v: k for k, v in LABEL.items()}
ec, eo, tc, to = {}, {}, {}, {}
for r in t4:
    k = (FAM_OF[r["model"]], ID_OF[r["strategy"]])
    ec[k] = 100.0 * (95 - int(r["correct_com_of_95"])) / 95
    eo[k] = 100.0 * (int(r["problems_own"]) - int(r["correct_own"])) / int(r["problems_own"])
    tc[k], to[k] = F(r, "tok_com_percent"), F(r, "tok_own_percent")
PAPER_T4 = """7.37 8.78 2.41 2.62 4.21 10.68 2.25 2.25 9.47 19.00 2.46 2.71 11.58 15.53 2.45 2.49
20.00 27.80 5.53 6.14 20.00 22.98 5.27 5.38 20.00 23.50 5.25 5.29 21.05 26.09 5.34 5.69
33.68 42.44 9.29 8.23 13.68 24.60 9.85 8.79 17.89 33.50 9.30 8.75 28.42 42.86 9.40 8.78
22.11 29.27 9.21 9.97 21.05 33.01 9.23 9.78 17.89 28.00 9.17 9.79 33.68 46.58 9.27 9.73
18.95 33.17 6.75 6.63 20.00 29.45 6.74 6.54 22.11 29.00 6.72 6.58 35.79 50.31 6.80 6.81
24.21 26.83 2.89 2.76 26.32 29.77 3.24 2.81 46.32 43.50 2.92 2.75 46.32 54.04 2.93 2.74
18.95 27.32 7.80 6.97 14.74 22.98 7.22 6.45 24.21 38.50 7.77 7.55 38.95 47.83 7.88 7.53
58.95 67.32 25.73 26.39 41.05 55.66 22.78 24.95 52.63 62.50 25.30 25.97 76.84 83.85 25.70 25.94
10.53 11.22 13.26 12.68 7.37 15.53 12.82 12.17 7.37 15.00 13.43 12.94 8.42 19.88 13.33 12.75
4.21 8.78 0.33 0.27 4.21 13.27 0.64 0.47 9.47 15.50 0.37 0.28 6.32 14.91 0.34 0.28
8.42 10.24 3.19 3.37 3.16 11.00 1.41 1.81 8.42 12.00 3.14 3.32 10.53 18.01 3.23 3.32""".split("\n")
for i, line in enumerate(PAPER_T4):
    sid = IDS[i]
    got = " ".join("%.2f %.2f %.2f %.2f" % (ec[(f, sid)], eo[(f, sid)], tc[(f, sid)], to[(f, sid)]) for f in FAMS)
    add("Table 4", "%s: Err Com, Err Own, Tok Com, Tok Own for Qwen, Claude, GPT, GLM" % NAME[sid], line, got,
        "paper_values/table4_single_strategy.csv")
inst_c, inst_o = load("optimization", "common95", "inputs", "instance_data.json"), load("optimization", "per_model", "inputs", "instance_data.json")
add("Sec. 5.3", "baseline tokens, common-solved set", "88,423, 109,974, 88,422, 87,469",
    join(["{:,}".format(inst_c[f]["baseline_tokens"]) for f in FAMS]), "optimization/common95/inputs/instance_data.json")
add("Sec. 5.3", "baseline tokens, own solved sets", "191,284, 357,820, 188,507, 150,138",
    join(["{:,}".format(inst_o[f]["baseline_tokens"]) for f in FAMS]), "optimization/per_model/inputs/instance_data.json")
src = "paper_values/table4_single_strategy.csv"
mean_c = {sid: sum(ec[(f, sid)] for f in FAMS) / 4 for sid in IDS}
add("Sec. 5.3.1", "mean error of Operations and of I/O (%)", "57.37, 35.79", "%.2f, %.2f" % (mean_c["08"], mean_c["06"]), src)
add("Sec. 5.3.1", "mean error of Control, Loops, Conditionals, Signatures (about 24%)", "24, 24, 24, 23",
    join([mean_c[s] for s in ("07", "05", "04", "03")], "%.0f"), src)
add("Sec. 5.3.1", "mean error of Comments, Blanks, Whitespace, Imports (about 6-8%)", "8, 6, 8, 8",
    join([mean_c[s] for s in ("09", "10", "11", "01")], "%.0f"), src)
agg_c = {f: sum(ec[(f, s)] for s in IDS) / 11 for f in FAMS}
agg_o = {f: sum(eo[(f, s)] for s in IDS) / 11 for f in FAMS}
add("Sec. 5.3.1", "aggregate error, Claude and GLM (%)", "15.98, 28.90", "%.2f, %.2f" % (agg_c["claude"], agg_c["glm"]), src)
add("Sec. 5.3.2", "aggregate error on own solved sets, Claude and GLM (%)", "24.45, 38.17", "%.2f, %.2f" % (agg_o["claude"], agg_o["glm"]), src)


def rank(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r, i = [0.0] * len(x), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return num / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5


add("Sec. 5.4.2", "Spearman correlation of token share and error, 44 observations", "0.48",
    "%.2f" % spearman([tc[(f, s)] for f in FAMS for s in IDS], [ec[(f, s)] for f in FAMS for s in IDS]), src)
add("Sec. 5.4.2", "the same per model: Qwen, Claude, GPT, GLM", "0.63, 0.53, 0.21, 0.38",
    join([spearman([tc[(f, s)] for s in IDS], [ec[(f, s)] for s in IDS]) for f in FAMS], "%.2f"), src)
pair_c = [spearman([ec[(a, s)] for s in IDS], [ec[(b, s)] for s in IDS]) for a, b in itertools.combinations(FAMS, 2)]
pair_o = [spearman([eo[(a, s)] for s in IDS], [eo[(b, s)] for s in IDS]) for a, b in itertools.combinations(FAMS, 2)]
add("Sec. 9.1.2", "pairwise Spearman of per-strategy errors, common-solved set (min, max)", "0.70, 0.93", "%.2f, %.2f" % (min(pair_c), max(pair_c)), src)
add("Sec. 9.1.2", "the same, own solved sets", "0.70, 0.89", "%.2f, %.2f" % (min(pair_o), max(pair_o)), src)
higher = [eo[k] - ec[k] for k in ec]
add("Sec. 9.1.2", "pairs with higher error on the own solved set; mean difference (points)", "43 of 44, 7.84",
    "%d of %d, %.2f" % (sum(1 for d in higher if d > 0), len(higher), sum(higher) / len(higher)), src)
fmt_share = [sum(tc[(f, s)] for s in ("01", "09", "10", "11")) for f in FAMS]
add("Sec. 9.1.4", "token share of Comments, Blanks, Whitespace and Imports (min, max %)", "17.1, 19.4", "%.1f, %.1f" % (min(fmt_share), max(fmt_share)), src)
fails, on, multi_share, survive = [], [], [], []
for f in FAMS:
    byt = {}
    for r in read("ablation", "per_model", "execution_run1", FAMN[f], "results", "ablation_results_long.csv"):
        if r["fully_correct"] != "True":
            byt.setdefault(r["task_id"], set()).add(r["category_number"])
    tot = sum(len(v) for v in byt.values())
    fails.append(tot)
    on.append("%d of %d" % (len(byt), N_OWN[f]))
    multi_share.append(100.0 * sum(len(v) for v in byt.values() if len(v) >= 2) / tot)
    survive.append(100.0 * (N_OWN[f] - len(byt)) / N_OWN[f])
src = "ablation/per_model/execution_run1/<model>/results/ablation_results_long.csv"
add("Sec. 9.1.3", "single-strategy failures on own solved sets", "601, 831, 640, 676", join(fails), src)
add("Sec. 9.1.3", "problems they fall on", "177 of 205, 277 of 309, 183 of 200, 157 of 161", join(on), src)
add("Sec. 9.1.3", "share on problems failing under at least two strategies (min, max %)", "91.2, 97.0", "%.1f, %.1f" % (min(multi_share), max(multi_share)), src)
add("Sec. 9.1.3", "solved problems surviving every single removal (min, max %)", "2.5, 13.7", "%.1f, %.1f" % (min(survive), max(survive)), src)

rep = open(p("ablation", "common95", "construction", "audits", "mutual_exclusivity", "stage7_mutual_exclusivity_report.txt")).read()
add("Sec. 5.2", "pairwise disjointness checks of the ownership maps", "5,225", "{:,}".format(int(re.search(r"actual checks\s*:\s*(\d+)", rep).group(1))),
    "ablation/common95/construction/audits/mutual_exclusivity/stage7_mutual_exclusivity_report.txt")
add("Sec. 5.3", "model-variant evaluations per run: common-solved set, own solved sets", "4,180, 9,625",
    "{:,}, {:,}".format(4 * 11 * 95, 11 * sum(N_OWN.values())), "4 models x 11 strategies x 95; 11 x (205 + 309 + 200 + 161)")

# =========================================================================================================
# Sections 6.5 to 7: budgets, frontiers, Table 5, runtime
# =========================================================================================================
bc, bo = load("optimization", "common95", "budget_selection", "selected_budgets.json"), load("optimization", "per_model", "budget_selection", "selected_budgets.json")
add("Sec. 6.5", "common-solved set: budgets from the procedure", "11, 19, 41, 71", join(bc["budgets_pp"]), "optimization/common95/budget_selection/selected_budgets.json")
add("Sec. 6.5", "common-solved set: targets from the procedure", "14, 18, 33, 48", join(bc["targets_pct"]), "optimization/common95/budget_selection/selected_budgets.json")
add("Sec. 6.5", "own solved sets: budgets and targets from the procedure", "16, 48, 80; 13, 27, 42",
    join(bo["budgets_pp"]) + "; " + join(bo["targets_pct"]), "optimization/per_model/budget_selection/selected_budgets.json")
fc, fo = load("optimization", "common95", "frontier", "frontier_verification.json"), load("optimization", "per_model", "frontier", "frontier_verification.json")
add("Sec. 6.5", "frontier points verified against the exact solution: common, own", "1,134, 1,002",
    "{:,}, {:,}".format(fc["ok"], fo["ok"]), "optimization/*/frontier/frontier_verification.json")
t5 = read("paper_values", "table5_heuristic_vs_milp.csv")
PAPER_T5 = {"Qwen3-Coder-Next": "29/30 24/25 29/30 24/25 26/30 21/25 30/30 25/25",
            "Claude Sonnet 4.6": "28/30 24/25 28/30 24/25 27/30 19/25 30/30 25/25",
            "GPT-5.4-mini": "30/30 25/25 30/30 25/25 28/30 21/25 30/30 25/25",
            "GLM-4.5-Air": "30/30 24/25 30/30 24/25 27/30 21/25 30/30 25/25",
            "All models": "117/120 97/100 117/120 97/100 108/120 82/100 120/120 100/100"}
for r in t5:
    got = " ".join(r[k] for k in ("tmeb_strict_com", "tmeb_strict_own", "tmeb_tie_adjusted_com", "tmeb_tie_adjusted_own",
                                  "emtt_strict_com", "emtt_strict_own", "emtt_tie_adjusted_com", "emtt_tie_adjusted_own"))
    add("Table 5", "%s: TMEB strict, TMEB tie-adjusted, EMTT strict, EMTT tie-adjusted (Com Own each)" % r["model"], PAPER_T5[r["model"]], got,
        "optimization/*/milp/milp_summary.json")
allr = t5[-1]
add("Sec. 7.2", "configurations with several optimal sets: common, own (all under EMTT)", "20, 22",
    "%s, %s" % (allr["emtt_multiple_optima_com"], allr["emtt_multiple_optima_own"]), "optimization/*/milp/milp_vs_heuristic_all.csv")
strict = sum(int(allr[k].split("/")[0]) for k in ("tmeb_strict_com", "tmeb_strict_own", "emtt_strict_com", "emtt_strict_own"))
tie = sum(int(allr[k].split("/")[0]) for k in ("tmeb_tie_adjusted_com", "tmeb_tie_adjusted_own", "emtt_tie_adjusted_com", "emtt_tie_adjusted_own"))
add("Summary of RQ2.2", "exact-set agreement; objective-level optimality (of 440)", "404 (91.8%), 434 (98.6%)",
    "%d (%.1f%%), %d (%.1f%%)" % (strict, 100.0 * strict / 440, tie, 100.0 * tie / 440), "optimization/*/milp/milp_summary.json")
for tag, folder, n_base in (("common", "common95", inst_c), ("own", "per_model", inst_o)):
    rows = read("optimization", folder, "milp", "milp_vs_heuristic_all.csv")
    beaten = [r for r in rows if r["problem"] == "TMEB" and r["beaten"] == "True"]
    got = "; ".join("%s beta %s E %s: %.2f vs %.2f" % (LABEL[r["model_family"]].split("-")[0].split(" ")[0], r["beta"], r["level"],
                                                         100 * F(r, "heuristic_objective") / n_base[r["model_family"]]["baseline_tokens"],
                                                         100 * F(r, "milp_objective") / n_base[r["model_family"]]["baseline_tokens"]) for r in beaten)
    paper = {"common": "Qwen3 beta 0.6 E 71: 42.94 vs 46.06; Claude beta 0.6 E 71: 56.97 vs 58.35; Claude beta 0.8 E 71: 49.75 vs 52.67",
             "own": "Qwen3 beta 0.4 E 48: 28.90 vs 29.62; Claude beta 0.4 E 80: 49.11 vs 49.15; GLM beta 0.4 E 80: 33.98 vs 34.58"}[tag]
    add("Sec. 7.2", "TMEB configurations below the optimum, %s set: heuristic vs optimal token reduction (%%)" % tag, paper, got,
        "optimization/%s/milp/milp_vs_heuristic_all.csv" % folder)
    loss = max(100 * (F(r, "milp_objective") - F(r, "heuristic_objective")) / n_base[r["model_family"]]["baseline_tokens"] for r in beaten)
    add("Sec. 7.2", "largest loss of token reduction, %s set (points)" % tag, {"common": "3.12", "own": "0.72"}[tag], "%.2f" % loss,
        "optimization/%s/milp/milp_vs_heuristic_all.csv" % folder)
    dis = [r for r in rows if r["problem"] != "TMEB" and r["strict_agree"] != "True"]
    b0 = sum(1 for r in dis if r["beta"] == "0")
    add("Sec. 7.2", "EMTT selections that differ from the solver's, %s set: total, at beta 0" % tag, {"common": "12, 12", "own": "18, 15"}[tag],
        "%d, %d" % (len(dis), b0), "optimization/%s/milp/milp_vs_heuristic_all.csv" % folder)
def exchanges(folder, script):
    """Exchanges adopted by the swap pass of the EMTT heuristic, per configuration (release code, stored inputs)."""
    text = open(p("optimization", folder, "scripts", script)).read()
    ns = {"INST": load("optimization", folder, "inputs", "instance_data.json")}
    exec(text[text.index("EPS = 1e-9"):text.index("def fmt(ids)")], ns)
    counts = []
    for fam in FAMS:
        inst = ns["Instance"](fam)
        ids = [s["id"] for s in inst.STRAT]
        for b in ns["BETAS"]:
            for tgt in ns["TARGETS"]:
                Tt = inst.base * tgt / 100.0
                S, n = inst.emtt_greedy(b, Tt), 0
                while True:
                    best, bestE = S, inst.E(S, b)
                    for i in S:
                        for j in ids:
                            if j in S:
                                continue
                            Sp = inst.cleanup(sorted([x for x in S if x != i] + [j]), b, Tt)
                            if inst.T(Sp) >= Tt - 1e-9 and inst.E(Sp, b) < bestE - 1e-9:
                                best, bestE = Sp, inst.E(Sp, b)
                    if best == S:
                        break
                    S, n = best, n + 1
                assert sorted(S) == inst.emtt2(b, Tt)
                counts.append(n)
    return counts


ex = exchanges("common95", "run_heuristics_bench95.py") + exchanges("per_model", "run_heuristics_permodel.py")
add("Sec. 6.3", "EMTT configurations; most exchanges adopted by the swap pass in any of them", "220, 2", "%d, %d" % (len(ex), max(ex)),
    "optimization/*/scripts/run_heuristics_*.py on optimization/*/inputs/instance_data.json")
rt = read("optimization", "runtime", "runtime_milp_vs_heuristic.csv")
sp = {}
for setname in ("common95", "permodel"):
    for prob in ("TMEB", "EMTT"):
        rs = [r for r in rt if r["instance_set"] == setname and r["problem"] == prob and r["model_family"] in FAMS]
        sp[(setname, prob)] = st.mean(F(r, "milp_ms") for r in rs) / st.mean(F(r, "heuristic_ms") for r in rs)
add("Sec. 7.3", "average speedup over the MILP, TMEB (own, common)", "329, 331", "%.0f, %.0f" % (sp[("permodel", "TMEB")], sp[("common95", "TMEB")]),
    "optimization/runtime/runtime_milp_vs_heuristic.csv")
add("Sec. 7.3", "average speedup over the MILP, EMTT (common, own)", "54, 61", "%.0f, %.0f" % (sp[("common95", "EMTT")], sp[("permodel", "EMTT")]),
    "optimization/runtime/runtime_milp_vs_heuristic.csv")

# =========================================================================================================
# Section 6.6 and Section 8: selections and their execution
# =========================================================================================================
com, own = read("paper_values", "selections_common_solved.csv"), read("paper_values", "selections_own_solved.csv")
src_c, src_o = "paper_values/selections_common_solved.csv", "paper_values/selections_own_solved.csv"
pick = {r["model"]: r for r in com if r["problem"] == "TMEB" and r["beta"] == "0.6" and r["budget_or_target"] == "19"}
add("Sec. 6.6", "TMEB at beta 0.6 and 19 points: token reduction (%) Qwen, Claude, GPT, GLM", "16.77, 22.67, 19.03, 16.56",
    join([F(pick[LABEL[f]], "predicted_token_percent") for f in FAMS], "%.2f"), src_c)
add("Sec. 6.6", "the selections behind them",
    "Comments + Blanks + Whitespace; Signatures + Comments; Imports + Comments + Whitespace; Comments + Whitespace",
    "; ".join(pick[LABEL[f]]["strategy_names"] for f in FAMS), src_c)
x = [F(r, "predicted_token_percent") for r in own if r["problem"] == "TMEB" and r["budget_or_target"] == "48" and r["beta"] != "0"]
add("Sec. 6.6", "own solved sets, 48 points and beta >= 0.4: predicted token reduction (min, max %)", "18.4, 29.7", "%.1f, %.1f" % (min(x), max(x)), src_o)
add("Sec. 6.6", "configurations: common, own, total", "240, 200, 440", join([len(com), len(own), len(com) + len(own)]), src_c + ", " + src_o)

t6 = read("paper_values", "table6_empirical_validation.csv")
PAPER_T6 = {("Qwen3-Coder-Next", "TMEB"): "26/30 -1.16 8.04 1.58 21/25 +1.27 5.42 1.36", ("Qwen3-Coder-Next", "EMTT"): "24/30 -1.68 7.52 0.71 22/25 +0.32 7.47 2.15",
            ("Claude Sonnet 4.6", "TMEB"): "25/30 +0.41 7.24 1.53 22/25 +2.11 5.92 1.21", ("Claude Sonnet 4.6", "EMTT"): "26/30 -2.65 6.44 1.21 25/25 -0.33 6.40 0.21",
            ("GPT-5.4-mini", "TMEB"): "25/30 -1.78 7.99 1.97 22/25 +0.23 5.73 2.04", ("GPT-5.4-mini", "EMTT"): "26/30 -3.94 7.38 0.54 22/25 -1.62 7.04 2.04",
            ("GLM-4.5-Air", "TMEB"): "26/30 -1.07 5.47 0.41 22/25 -2.57 7.89 0.29", ("GLM-4.5-Air", "EMTT"): "29/30 -4.41 8.13 0.60 22/25 -4.26 9.47 2.12"}
for r in t6:
    got = " ".join(r[k] for k in ("met_com", "mean_diff_com", "mean_abs_diff_com", "max_dev_com", "met_own", "mean_diff_own", "mean_abs_diff_own", "max_dev_own"))
    add("Table 6", "%s %s: Met, mean diff., mean |diff.|, max dev. (common, then own)" % (r["model"], r["problem"]), PAPER_T6[(r["model"], r["problem"])], got,
        "paper_values/table6_empirical_validation.csv")


def sets_of(folder_parts, n_key):
    rows = read(*folder_parts, "results_asrun", "empirical_error_per_subset.csv")
    ek = next(k for k in rows[0] if "mpirical error" in k)
    return [(r.get("Model"), r["Subset"].replace("sub-", "").split("-"), float(r[ek])) for r in rows]


sets_c = sets_of(("empirical_validation", "common95"), 95)
n_c = len(sets_c)
sets_o = {f: sets_of(("empirical_validation", "per_model", FAMN[f]), N_OWN[f]) for f in FAMS}
n_o = sum(len(v) for v in sets_o.values())
units_o = sum(len(sets_o[f]) * N_OWN[f] for f in FAMS)
src_e = "empirical_validation/*/results_asrun/empirical_error_per_subset.csv"
add("Sec. 8", "distinct non-empty strategy sets executed: common, own, total", "90, 69, 159", join([n_c, n_o, n_c + n_o]), src_e)
add("Sec. 8", "model-variant evaluations: common, own, total", "8,550, 15,002, 23,552", "{:,}, {:,}, {:,}".format(n_c * 95, units_o, n_c * 95 + units_o), src_e)
tov = load("timeouts", "overview", "analysis", "timeouts_overview.json")
u_c, u_o = tov["common95"]["all"]["total"]["unresolved"], tov["permodel"]["all"]["total"]["unresolved"]
src_t = "timeouts/overview/analysis/timeouts_overview.json"
add("Sec. 8", "evaluations with an unresolved partial timeout: common, own, total (share)", "92, 951, 1,043 (4.43%)",
    "%d, %d, %s (%.2f%%)" % (u_c, u_o, "{:,}".format(u_c + u_o), 100.0 * (u_c + u_o) / (n_c * 95 + units_o)), src_t)


def tmeb_stats(sel, tag, src):
    t = [r for r in sel if r["problem"] == "TMEB"]
    miss = [r for r in t if r["constraint_met"] == "no"]
    by = {b: sum(1 for r in miss if r["beta"] == b) for b in BETAS}
    hi = [r for r in t if r["beta"] in ("0.6", "0.8", "1")]
    return t, miss, by, hi


t, miss, by, hi = tmeb_stats(com, "common", src_c)
add("Sec. 8.1", "common-solved set: budgets met", "102 of 120 (85%)", "%d of %d (%.0f%%)" % (len(t) - len(miss), len(t), 100.0 * (len(t) - len(miss)) / len(t)), src_c)
add("Sec. 8.1", "common-solved set: exceedances total, at beta 0, at beta 0.4", "18, 14, 4", join([len(miss), by["0"], by["0.4"]]), src_c)
add("Sec. 8.1", "the four at beta 0.4", "Claude 41, Claude 71, GPT 41, GLM 11",
    join(["%s %s" % (r["model"].split("-")[0].split(" ")[0], r["budget_or_target"]) for r in miss if r["beta"] == "0.4"]), src_c)
add("Sec. 8.1", "largest of these four exceedances (points)", "4.8",
    "%.1f" % max(F(r, "measured_error") - F(r, "budget_or_target") for r in miss if r["beta"] == "0.4"), src_c)
add("Sec. 8.1", "common-solved set, beta >= 0.6: budgets met", "72 of 72", "%d of %d" % (sum(1 for r in hi if r["constraint_met"] == "yes"), len(hi)), src_c)
mad = {b: st.mean(abs(F(r, "measured_minus_predicted")) for r in t if r["beta"] == b) for b in BETAS}
add("Sec. 8.1", "closest error prediction under TMEB, common-solved set: beta, mean absolute difference", "0.4, 3.0",
    "%s, %.1f" % (min(mad, key=mad.get), min(mad.values())), src_c)
t, miss, by, hi = tmeb_stats(own, "own", src_o)
add("Sec. 8.1", "own solved sets: budgets met", "87 of 100 (87%)", "%d of %d (%.0f%%)" % (len(t) - len(miss), len(t), 100.0 * (len(t) - len(miss)) / len(t)), src_o)
add("Sec. 8.1", "own solved sets: configurations that keep the baseline", "40", sum(1 for r in t if r["n_strategies"] == "0"), src_o)
add("Sec. 8.1", "own solved sets: exceedances total, at beta 0", "13, 12", join([len(miss), by["0"]]), src_o)
q = next(r for r in miss if r["beta"] == "0.4")
add("Sec. 8.1", "the one at beta 0.4: model, budget, selection, measured, predicted", "Qwen3-Coder-Next, 16, Comments + Whitespace, 23.90, 15.32",
    "%s, %s, %s, %.2f, %.2f" % (q["model"], q["budget_or_target"], q["strategy_names"], F(q, "measured_error"), F(q, "predicted_error")), src_o)
add("Sec. 8.1", "own solved sets, beta >= 0.6: budgets met", "60 of 60", "%d of %d" % (sum(1 for r in hi if r["constraint_met"] == "yes"), len(hi)), src_o)
hb = [r for r in t if r["beta"] != "0" and r["budget_or_target"] in ("48", "80")]
add("Sec. 8.1", "own solved sets, 48 and 80 points, beta >= 0.4: budgets met", "32 of 32", "%d of %d" % (sum(1 for r in hb if r["constraint_met"] == "yes"), len(hb)), src_o)
dev_c = max(abs(F(r, "measured_token_percent") - F(r, "predicted_token_percent")) for r in com)
dev_o = max(abs(F(r, "measured_token_percent") - F(r, "predicted_token_percent")) for r in own)
add("Sec. 8.1", "largest deviation of the measured token reduction from the prediction: common, own (points)", "1.97, 2.15", "%.2f, %.2f" % (dev_c, dev_o), src_c + ", " + src_o)

tc_, to_ = tov["common95"]["tmeb_sets"], tov["permodel"]["tmeb_sets"]
add("Sec. 8.1", "unresolved partial timeouts among the failures of the TMEB sets, common", "52 of 2,114 (2.5%)",
    "%d of %s (%.1f%%)" % (tc_["total"]["unresolved"], "{:,}".format(tc_["total"]["failures"]), tc_["total"]["unresolved_share_of_failures_pct"]), src_t)
add("Sec. 8.1", "the same, own solved sets", "570 of 5,048 (11.3%)",
    "%d of %s (%.1f%%)" % (to_["total"]["unresolved"], "{:,}".format(to_["total"]["failures"]), to_["total"]["unresolved_share_of_failures_pct"]), src_t)
add("Sec. 8.1", "per model, common: Qwen, Claude, GPT, GLM", "20, 0, 23, 9", join([tc_[f]["unresolved"] for f in FAMS]), src_t)
add("Sec. 8.1", "per model, own: Qwen, Claude, GPT, GLM", "152, 270, 59, 89", join([to_[f]["unresolved"] for f in FAMS]), src_t)
cc, co = tov["common95"]["configs"]["total"], tov["permodel"]["configs"]["total"]
add("Sec. 8.1", "budgets met with unresolved timeouts counted as correct: common, own", "105 of 120, 89 of 100",
    "%d of %d, %d of %d" % (cc["within_lower"], cc["n"], co["within_lower"], co["n"]), src_t)
persist = (cc["n"] - cc["within_lower"]) + (co["n"] - co["within_lower"])
total_ex = (cc["n"] - cc["within_upper"]) + (co["n"] - co["within_upper"])
flips = cc["flips"] + co["flips"]
at0 = sum(1 for r in com + own if r["problem"] == "TMEB" and r["constraint_met"] == "no" and r["beta"] == "0") - sum(1 for fl in flips if fl["beta"] == "0")
at04 = sum(1 for r in com + own if r["problem"] == "TMEB" and r["constraint_met"] == "no" and r["beta"] == "0.4") - sum(1 for fl in flips if fl["beta"] == "0.4")
add("Sec. 8.1", "exceedances that persist; of them at beta 0 and at beta 0.4", "26 of 31, 22, 4", "%d of %d, %d, %d" % (persist, total_ex, at0, at04), src_t)
e16 = load("timeouts", "e16", "analysis", "timeout_bounds_e16.json")["rows"]
row = next(r for r in e16 if r["model"] == "qwen" and r["beta"] == "0.4")
add("Sec. 8.1", "Qwen at 16 points and beta 0.4 with unresolved timeouts counted as correct (%)", "17.56", "%.2f" % row["error_lower"],
    "timeouts/e16/analysis/timeout_bounds_e16.json")


def emtt_stats(sel):
    e = [r for r in sel if r["problem"] == "EMTT"]
    sh = [r for r in e if r["constraint_met"] == "no"]
    return e, sh


e, sh = emtt_stats(com)
add("Sec. 8.2", "common-solved set: token targets met", "105 of 120 (87.5%)", "%d of %d (%.1f%%)" % (len(e) - len(sh), len(e), 100.0 * (len(e) - len(sh)) / len(e)), src_c)
add("Sec. 8.2", "common-solved set: shortfalls, and the targets they occur at", "15; 33, 48", "%d; %s" % (len(sh), join(sorted(set(r["budget_or_target"] for r in sh)))), src_c)
d = [abs(F(r, "measured_token_percent") - F(r, "predicted_token_percent")) for r in sh]
add("Sec. 8.2", "deviation of the measured from the predicted reduction in these 15 (min, max points)", "0.1, 1.2", "%.1f, %.1f" % (min(d), max(d)), src_c)
d = [F(r, "budget_or_target") - F(r, "measured_token_percent") for r in sh]
add("Sec. 8.2", "(not quoted) distance below the target in these 15 (min, max points)", "", "%.2f, %.2f" % (min(d), max(d)), src_c)
mad_c = {b: st.mean(abs(F(r, "measured_minus_predicted")) for r in e if r["beta"] == b) for b in BETAS}
add("Sec. 8.2", "closest error prediction under EMTT, common-solved set: beta, mean absolute difference", "0.4, 3.0",
    "%s, %.1f" % (min(mad_c, key=mad_c.get), min(mad_c.values())), src_c)
e2, sh2 = emtt_stats(own)
add("Sec. 8.2", "own solved sets: token targets met", "91 of 100 (91%)", "%d of %d (%.0f%%)" % (len(e2) - len(sh2), len(e2), 100.0 * (len(e2) - len(sh2)) / len(e2)), src_o)
add("Sec. 8.2", "own solved sets: shortfalls, and the target they occur at", "9; 42", "%d; %s" % (len(sh2), join(sorted(set(r["budget_or_target"] for r in sh2)))), src_o)
met = len(e) - len(sh) + len(e2) - len(sh2)
add("Sec. 8.2", "token targets met overall", "196 of 220 (89.1%)", "%d of %d (%.1f%%)" % (met, len(e) + len(e2), 100.0 * met / (len(e) + len(e2))), src_c + ", " + src_o)
worst = max(F(r, "budget_or_target") - F(r, "measured_token_percent") for r in sh + sh2)
add("Sec. 8.2", "largest shortfall below a target (points; quoted as within 2.2)", "2.2", "%.1f" % (int(worst * 10 + 0.999) / 10.0), src_c + ", " + src_o)
mad_o = {b: st.mean(abs(F(r, "measured_minus_predicted")) for r in e2 if r["beta"] == b) for b in BETAS}
add("Sec. 8.2", "closest error prediction under EMTT, own solved sets: beta; distance of beta 0.4 from it", "0.6, 0.2",
    "%s, %.1f" % (min(mad_o, key=mad_o.get), mad_o["0.4"] - min(mad_o.values())), src_o)


def bracket(sets, errs):
    """multi-strategy sets, how many lie between the largest and the summed single error, effective beta of each"""
    multi, within, eff = 0, 0, []
    for ids, emp in sets:
        if len(ids) < 2:
            continue
        ev = [errs[i] for i in ids]
        multi += 1
        within += 1 if max(ev) - 1e-9 <= emp <= sum(ev) + 1e-9 else 0
        eff.append((emp - max(ev)) / (sum(ev) - max(ev)))
    return multi, within, st.median(eff)


mc = [bracket([(ids, emp) for m, ids, emp in sets_c if m == f], {s: ec[(f, s)] for s in IDS}) for f in FAMS]
mo = [bracket([(ids, emp) for m, ids, emp in sets_o[f]], {s: eo[(f, s)] for s in IDS}) for f in FAMS]
add("Sec. 8.2", "common-solved set: multi-strategy sets; measured error between the largest and the summed error", "82, 73",
    "%d, %d" % (sum(x[0] for x in mc), sum(x[1] for x in mc)), src_e)
add("Sec. 8.2", "common-solved set: median effective beta Qwen, Claude, GPT, GLM", "0.31, 0.35, 0.31, 0.28", join([x[2] for x in mc], "%.2f"), src_e)
add("Sec. 8.2", "own solved sets: multi-strategy sets; between the largest and the summed error", "64, 61",
    "%d, %d" % (sum(x[0] for x in mo), sum(x[1] for x in mo)), src_e)
add("Sec. 8.2", "own solved sets: median effective beta Qwen, Claude, GPT, GLM", "0.33, 0.38, 0.28, 0.26", join([x[2] for x in mo], "%.2f"), src_e)

# =========================================================================================================
# Section 8.3: constraint-aware beta (computed from the ten-run means; see README)
# =========================================================================================================
fixed_t, fixed_e, fixed_tok = {}, {}, {}
for b in BETAS:
    tt, ee = [], []
    for f in FAMS:
        tt += [r for r in read("empirical_validation", "common95", "results", "%s_final_results_tmeb.csv" % f) if r["beta"] == b]
        ee += [r for r in read("empirical_validation", "common95", "results", "%s_final_results_emtt.csv" % f) if r["beta"] == b]
    fixed_t[b] = sum(1 for r in tt if r["Empirical error within budget"] == "yes")
    fixed_e[b] = sum(1 for r in ee if r["Empirical reduction meets target"] == "yes")
    fixed_tok[b] = st.mean(float(r["Empirical Token %"] or 0) if (r["Categories"] or "")[:1].isdigit() else 0.0 for r in tt)
chosen_t, chosen_e = [], []
for f in FAMS:
    for r in read("beta_selection", "results", f, "chosen_paper_grid.csv"):
        chosen_t.append(dict(r, model=LABEL[f]))
    for r in read("beta_selection", "results", f, "emtt_chosen_paper_grid.csv"):
        chosen_e.append(dict(r, model=LABEL[f]))
matched = read("longcodezip", "common95", "selection", "matched_rates_tmeb_bench95.csv")
src_b = "beta_selection/results/<model>/chosen_paper_grid.csv, emtt_chosen_paper_grid.csv"
src_f = "empirical_validation/common95/results/<model>_final_results_{tmeb,emtt}.csv"
add("Sec. 8.3", "TMEB: budgets met by the rule", "23 of 24", "%d of %d" % (sum(1 for r in chosen_t if r["emp_within_budget"] == "yes"), len(chosen_t)), src_b)
add("Sec. 8.3", "TMEB: budgets met at fixed beta 0, 0.4, 0.6, 0.8, 1", "10, 20, 24, 24, 24", join([fixed_t[b] for b in BETAS]), src_f)
m = next(r for r in chosen_t if r["emp_within_budget"] != "yes")
add("Sec. 8.3", "TMEB: the one exceedance: model, budget, measured error", "Claude Sonnet 4.6, 71, 75.79",
    "%s, %.0f, %.2f" % (m["model"], F(m, "budget"), F(m, "empirical_error")), src_b)
add("Sec. 8.3", "TMEB: mean measured token reduction of the rule (%)", "20.31", "%.2f" % st.mean(F(r, "meas_T") for r in matched),
    "longcodezip/common95/selection/matched_rates_tmeb_bench95.csv (column meas_T)")
add("Sec. 8.3", "TMEB: the same at fixed beta 1, 0.6, 0.8 (%)", "16.20, 18.65, 17.03", join([fixed_tok[b] for b in ("1", "0.6", "0.8")], "%.2f"), src_f)
add("Sec. 8.3", "EMTT: targets met by the rule", "19 of 24", "%d of %d" % (sum(1 for r in chosen_e if r["emp_meets_target"] == "yes"), len(chosen_e)), src_b)
add("Sec. 8.3", "EMTT: targets met at fixed beta 0, 0.4, 0.6, 0.8, 1", "24, 19, 20, 21, 21", join([fixed_e[b] for b in BETAS]), src_f)
shf = [F(r, "target") - F(r, "empirical_T_pct") for r in chosen_e if r["emp_meets_target"] != "yes"]
add("Sec. 8.3", "EMTT: shortfalls of the rule, and the largest (points; quoted as below one)", "5, below 1", "%d, %s" % (len(shf), "below 1" if max(shf) < 1 else "%.2f" % max(shf)), src_b)
n1 = sum(1 for r in chosen_e if abs(F(r, "beta_star") - 1) < 1e-9)
add("Sec. 8.3", "EMTT: configurations where the rule selects beta 1, and a smaller value", "18, 6", "%d, %d" % (n1, len(chosen_e) - n1), src_b)
rows83 = []
for r in chosen_t:
    rows83.append({"problem": "TMEB", "model": r["model"], "budget_or_target": "%g" % F(r, "budget"), "selected_beta": "%g" % F(r, "beta_star"),
                   "strategies": r["S_star"] or "(none)", "failure_union_estimate": r["E_hat"], "predicted_token_percent": r["T_pct"],
                   "measured_error": r["empirical_error"], "constraint_met": r["emp_within_budget"]})
for r in chosen_e:
    rows83.append({"problem": "EMTT", "model": r["model"], "budget_or_target": "%g" % F(r, "target"), "selected_beta": "%g" % F(r, "beta_star"),
                   "strategies": r["S_star"] or "(none)", "failure_union_estimate": r["E_hat"], "predicted_token_percent": r["T_pct"],
                   "measured_error": r["empirical_error"], "constraint_met": r["emp_meets_target"]})
with open(os.path.join(OUT, "section83_beta_selection.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows83[0].keys()))
    w.writeheader()
    w.writerows(rows83)

# =========================================================================================================
# Section 8.4: LongCodeZip
# =========================================================================================================
cal = {}
for f in FAMS:
    for r in read("longcodezip", "common95", "selection", "calibrated_rates_%s.csv" % f):
        cal[(r["model"], r["budget"])] = r
lz = {(r["family"], str(int(float(r["budget_pp"])))): r for r in read("longcodezip", "common95", "results", "lcz_error_per_configuration.csv") if r["kind"] != "fixed"}
pairs = []
for r in matched:
    c, l = cal[(r["model"], r["budget"])], lz[(r["model"], r["budget"])]
    te, le = F(r, "emp_err"), F(l, "error_pp")
    pairs.append({"model": LABEL[r["model"]], "error_budget": r["budget"], "selected_beta": "%g" % F(r, "beta"), "tmeb_strategies": r["set"] if r["set"] not in ("", "-") else "(none)",
                  "tmeb_token_reduction": "%.4f" % F(r, "meas_T"), "tmeb_error": "%.4f" % te, "lcz_rate": c["calibrated_rate"],
                  "lcz_token_reduction": "%.4f" % F(c, "achieved_reduction_visible_pct"), "lcz_error": "%.4f" % le,
                  "token_reduction_difference": "%.4f" % (F(c, "achieved_reduction_visible_pct") - F(r, "meas_T")),
                  "no_compression_setting": "yes" if F(c, "calibrated_rate") >= 1 - 1e-9 else "no",
                  "lower_error": "TMEB" if te < le - 1e-9 else ("LongCodeZip" if le < te - 1e-9 else "tie")})
with open(os.path.join(OUT, "section84_longcodezip_pairs.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(pairs[0].keys()))
    w.writeheader()
    w.writerows(pairs)
src_l = "paper_values/section84_longcodezip_pairs.csv"
nz = [q for q in pairs if q["no_compression_setting"] == "no"]
add("Sec. 8.4", "comparisons with compression; matched within 0.25; largest difference (points); no-compression setting", "21, 17, 6.17, 3",
    "%d, %d, %.2f, %d" % (len(nz), sum(1 for q in nz if abs(F(q, "token_reduction_difference")) <= 0.25),
                           max(abs(F(q, "token_reduction_difference")) for q in nz), len(pairs) - len(nz)), src_l)
add("Sec. 8.4", "lower error: strategy-level minimization, LongCodeZip (of 24)", "17, 7",
    "%d, %d" % (sum(1 for q in pairs if q["lower_error"] == "TMEB"), sum(1 for q in pairs if q["lower_error"] == "LongCodeZip")), src_l)
b71 = read("longcodezip", "beta71", "analysis", "lcz71_beta_pairs.csv")
close = [r for r in b71 if abs(F(r, "match_diff")) <= 0.25]
src_7 = "longcodezip/beta71/analysis/lcz71_beta_pairs.csv"
add("Sec. 8.4", "71-point budget across beta: comparisons; matched within 0.25; largest difference of the others (points)", "20, 16, 9.42",
    "%d, %d, %.2f" % (len(b71), len(close), max(abs(F(r, "match_diff")) for r in b71)), src_7)
add("Sec. 8.4", "71-point budget: LongCodeZip lower (of 20); of the closely matched", "20, 16",
    "%d, %d" % (sum(1 for r in b71 if r["lower"] == "LongCodeZip"), sum(1 for r in close if r["lower"] == "LongCodeZip")), src_7)
add("Sec. 8.4", "error reduction in the closely matched comparisons (min, max points)", "6.32, 36.84",
    "%.2f, %.2f" % (min(F(r, "dE") for r in close), max(F(r, "dE") for r in close)), src_7)
add("Sec. 8.4", "budgets met at 71 points: LongCodeZip, TMEB", "20, 15",
    "%d, %d" % (sum(1 for r in b71 if r["lcz_within"] == "True"), sum(1 for r in b71 if r["tmeb_within"] == "True")), src_7)
secs = []
for name in os.listdir(p("longcodezip", "common95", "compression")):
    if name.startswith("compression_log_") and name.endswith(".jsonl"):
        with open(p("longcodezip", "common95", "compression", name)) as fh:
            secs += [json.loads(line)["compression_seconds"] for line in fh if line.strip()]
add("Sec. 8.4", "mean LongCodeZip scoring time per program (seconds)", "4.8", "%.1f" % st.mean(secs), "longcodezip/common95/compression/compression_log_*.jsonl")

# =========================================================================================================
with open(os.path.join(OUT, "paper_numbers.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(LEDGER[0].keys()))
    w.writeheader()
    w.writerows(LEDGER)
quoted = [r for r in LEDGER if r["paper_value"] != ""]
differ = [r for r in quoted if r["agrees"] != "yes"]
print("%d quoted numbers checked, %d agree, %d differ" % (len(quoted), len(quoted) - len(differ), len(differ)))
for r in differ:
    print("  %-22s %s\n      paper: %s\n      here:  %s" % (r["paper_location"], r["quantity"], r["paper_value"], r["repository_value"]))
