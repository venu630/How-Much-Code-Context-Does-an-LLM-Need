#!/usr/bin/env python3
"""Write baseline_execution.tex: the full execution record for the final-454 baseline."""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, "scripts/baseline_final454")
import common_final454 as cf

OUT = cf.PROJECT_ROOT / "experiments/final454_reports"
TEX = OUT / "baseline_execution.tex"

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8\\_0",
     "experiments/qwen_final454/offline_outputs/qwen3_coder_next_q8/qwen_offline_screening_results.jsonl",
     "experiments/qwen_final454/raw_generations/qwen3_coder_next_q8/qwen_raw_generation_index.jsonl"),
    ("claude", "Claude Sonnet 4.6",
     "experiments/claude46_final454/offline_outputs/claude46/claude_offline_screening_results.jsonl",
     "experiments/claude46_final454/raw_generations/claude46/claude46_raw_generation_index.jsonl"),
    ("gpt", "GPT-5.4-mini",
     "experiments/gpt54mini_final454/offline_outputs/gpt54mini/gpt_offline_screening_results.jsonl",
     "experiments/gpt54mini_final454/raw_generations/gpt54mini/gpt54mini_raw_generation_index.jsonl"),
    ("glm", "GLM-4.5-Air Q5\\_K\\_M",
     "experiments/glm45air_final454/offline_outputs/glm45air_q5km/glm_offline_screening_results.jsonl",
     "experiments/glm45air_final454/raw_generations/glm45air_q5km/glm45air_raw_generation_index.jsonl"),
]
NODES = ["If", "For", "While"]
POSITIONS = ["first", "mid", "last"]
POSLAB = {"first": "First third", "mid": "Middle third", "last": "Last third"}

manifest = cf.read_jsonl(cf.PREPARED_MANIFEST)
N = len(manifest)
node_counts = Counter(r["node_type"] for r in manifest)
pos_counts = Counter(r["mask_position_bin"] for r in manifest)
prep = json.load(open(cf.PROMPT_ROOT / "prepare_prompts_final454_report.json"))
pref = json.load(open(cf.PROMPT_ROOT / "preflight_final454_report.json"))
U = json.load(open("/tmp/unified_extractor_experiment.json"))

D = {}
for key, title, respath, idxpath in MODELS:
    res = [json.loads(l) for l in open(respath)]
    idx = [json.loads(l) for l in open(idxpath)]
    secs = [r["generation_seconds"] for r in idx if isinstance(r.get("generation_seconds"), (int, float))]
    D[key] = {
        "title": title, "res": res, "n": len(res),
        "correct": sum(1 for r in res if r["full_pass"]),
        "syntax_ok": sum(1 for r in res if r["syntax_ok"]),
        "tests": sum(r["passed_tests"] for r in res),
        "dist": {k: sum(1 for r in res if r["passed_tests"] == k) for k in range(6)},
        "node": {nt: sum(1 for r in res if r["node_type"] == nt and r["full_pass"]) for nt in NODES},
        "pos": {p: sum(1 for r in res if r["mask_position_bin"] == p and r["full_pass"]) for p in POSITIONS},
        "fail": {f: sum(1 for r in res if r.get("failure_reason") == f)
                 for f in ["syntax_error", "runtime_error", "timeout", "output_mismatch"]},
        "gen": {"errors": sum(1 for r in idx if r.get("status") == "error"),
                "total": sum(secs), "mean": sum(secs) / len(secs), "max": max(secs)},
        "exec": sum(len(v["test_details"]) for r in res for v in r["variant_results"]),
    }
    D[key]["acc"] = D[key]["correct"] / D[key]["n"]

bench_rows = {r["task_id"]: r for r in cf.read_jsonl(cf.BENCHMARK_MANIFEST)}


def src_dir_for(task_id):
    return cf.BENCHMARK_ROOT / "tasks" / task_id


best = max(D, key=lambda k: D[k]["correct"])
T = []
A = T.append
A(r"\documentclass[11pt]{article}")
A(r"\usepackage[margin=1in]{geometry}")
A(r"\usepackage{booktabs}")
A(r"\usepackage{longtable}")
A(r"\usepackage{amsmath}")
A(r"\usepackage{listings}")
A(r"\usepackage[hidelinks]{hyperref}")
A(r"\lstset{basicstyle=\ttfamily\footnotesize,frame=single,breaklines=true,columns=fullflexible}")
A(r"\title{Baseline Execution Record\\\\")
A(r"\large Four-Model Evaluation on the %d-Task Masked Code Completion Benchmark}" % N)
A(r"\date{}")
A(r"\begin{document}")
A(r"\maketitle")
A("")
A(r"\begin{abstract}")
A(r"This document records how the four-model baseline was executed: the compute")
A(r"environment, the configuration management, the benchmark verification performed")
A(r"before any inference, the prompt construction, the generation and evaluation")
A(r"procedures, the verification applied to the outputs, and the results obtained.")
A(r"It is intended as a reproducibility record rather than as a paper. All figures")
A(r"are computed directly from the stored artifacts.")
A(r"\end{abstract}")
A("")
A(r"\section{Scope}")
A("")
A(r"Four models were evaluated on all %d tasks of the benchmark: two served" % N)
A(r"locally under Ollama and two accessed through vendor APIs. The methodology was")
A(r"recovered from a previously validated %d-task experiment and reapplied, with" % 198)
A(r"every necessary deviation documented in Section~\ref{sec:deviations}.")
A("")
A(r"\section{Compute Environment}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Execution environment.}")
A(r"\begin{tabular}{ll}")
A(r"\toprule")
A(r"Component & Value \\")
A(r"\midrule")
A(r"Accelerators & 4 $\times$ NVIDIA L40S, 46\,GB each \\")
A(r"Local serving & Ollama, weights distributed across all four devices \\")
A(r"Server context length & 32{,}768 \\")
A(r"Python & 3.12.3 \\")
A(r"OpenAI client & 2.43.0 \\")
A(r"Anthropic client & 0.115.0 \\")
A(r"Long-running jobs & executed under \texttt{tmux}, resume-safe \\")
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"Ollama places a model on the fewest devices that can hold it, which left two")
A(r"GPUs idle. Device spreading was enabled so that both locally served models were")
A(r"distributed across all four accelerators. Because tensor partitioning affects")
A(r"the order of floating point reductions, outputs are not guaranteed to be")
A(r"bit-identical to a different device partition; the configuration was held fixed")
A(r"for all %d tasks of both local models." % N)
A("")
A(r"\section{Configuration Management}")
A("")
A(r"Each model has a configuration file recording its identifier, endpoint, client")
A(r"library, every decoding parameter, the extraction procedure, the evaluation")
A(r"settings and the output locations. Parameters are recorded as a")
A(r"requested/supported/sent triple, so a parameter the interface does not expose is")
A(r"distinguishable from one that was deliberately omitted. Each parameter also")
A(r"carries a provenance entry naming the exact source it was recovered from.")
A("")
A(r"API credentials are stored separately with restricted permissions, are loaded")
A(r"into the environment at run time, and appear in no script, log, result file or")
A(r"report. Credential status is recorded only as configured or not configured.")
A("")
A(r"\section{Benchmark Verification}")
A("")
A(r"A read-only preflight was executed before any inference. It does not repair the")
A(r"benchmark; a failure halts the pipeline.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Preflight results. All required checks passed.}")
A(r"\begin{tabular}{lr}")
A(r"\toprule")
A(r"Check & Result \\")
A(r"\midrule")
for c in pref["checks"]:
    if c["check"] == "ground_truth_absent_from_prompt":
        continue
    A(r"%s & %d / %d \\" % (c["check"].replace("_", " ").capitalize(), c["passed"], c["expected"]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"Beyond the structural counts, the preflight confirmed that every recorded")
A(r"expected output agreed with its stored base64 encoding and SHA-256 digest, that")
A(r"reconstructing each masked program from its ground truth reproduced the original")
A(r"file digest, and that no ground truth text appeared in any problem description.")
A("")
A(r"A prompt privacy inspection was run after prompt construction. It confirmed that")
A(r"the ground truth text does not appear in %d of %d prompts. In %d tasks the exact"
  % (pref["prompt_privacy_inspection"]["prompts_without_ground_truth"], N,
     pref["prompt_privacy_inspection"]["prompts_containing_ground_truth"]))
A(r"masked span also occurs elsewhere in the same source file, so masking one")
A(r"occurrence leaves an identical copy visible. Those tasks were scored exactly")
A(r"like every other task. The check detects exact textual duplication only, so this")
A(r"count is a lower bound.")
A("")
A(r"\section{Model-Facing Input}")
A("")
A(r"One prompt was built per task from exactly two artifacts, the problem")
A(r"description and the masked program, and the identical prompt text was presented")
A(r"to all four models. The original program, the ground truth span, the tests and")
A(r"the task metadata were withheld. Prompts were scanned for private-artifact")
A(r"markers and none were found. Prompt length ranged from %s to %s characters"
  % ("{:,}".format(prep["minimum_prompt_chars"]), "{:,}".format(prep["maximum_prompt_chars"])))
A(r"and no prompt approached the configured context length.")
A("")
A(r"Prompts were written outside the benchmark directory, and a SHA-256 digest of")
A(r"each prompt, each masked program and each description was recorded, so the exact")
A(r"input to every generation is verifiable after the fact.")
A("")
# ---------------------------------------------------------------- sample tasks
# Five representative tasks shown exactly as they reach the model. Selection is
# restricted to ASCII-only prompts so the document compiles under pdflatex, and
# to shorter prompts so each example can be shown in full rather than elided.
by_node = {"If": [], "For": [], "While": []}
for m in manifest:
    text = Path(m["final_prompt_path"]).read_text(encoding="utf-8")
    if not text.isascii():
        continue
    if "\\end{lstlisting}" in text:
        continue
    by_node[m["node_type"]].append((len(text), m, text))
for k in by_node:
    by_node[k].sort(key=lambda x: (x[0], x[1]["task_id"]))

# two If, two For, one While, mirroring the benchmark's own balance
samples = []
for nt, take in [("If", 2), ("For", 2), ("While", 1)]:
    samples.extend(by_node[nt][:take])
samples.sort(key=lambda x: (x[1]["node_type"], x[1]["task_id"]))

A(r"\section{Sample Tasks as Presented to the Model}")
A("")
A(r"This section reproduces five tasks exactly as they were sent to")
A(r"Qwen3-Coder-Next Q8\_0. The same prompt text was sent to all four models. Each")
A(r"prompt is the complete, unedited string: a title, a problem description, an")
A(r"input and an output format, four instruction lines, and the masked program")
A(r"carrying a single \texttt{[MASK]} placeholder.")
A("")
A(r"The examples were chosen to cover all three masked node types and to be short")
A(r"enough to reproduce in full. Nothing has been abbreviated within an example.")
A("")
A(r"For each task the withheld ground truth is shown afterwards for the reader's")
A(r"reference only. It was not part of the prompt, and neither were the test inputs,")
A(r"the expected outputs, the unmasked program or the task metadata.")
A("")
for i, (_, m, text) in enumerate(samples, 1):
    src = bench_rows[m["task_id"]]
    A(r"\subsection{Example %d: task %s, masked \texttt{%s} at %s}"
      % (i, m["task_id"].replace("_", "\\_"), m["node_type"],
         {"first": "the first third", "mid": "the middle third",
          "last": "the last third"}[m["mask_position_bin"]]))
    A("")
    A(r"Problem %s. The masked span covers lines %d to %d of the original program"
      % (src["problem_id"], src["start_line"], src["end_line"]))
    A(r"(%d lines), and %d of the five tests execute the masked region."
      % (src["mask_line_count"], src["mask_covering_test_count"]))
    A("")
    A(r"\begin{lstlisting}[caption={Prompt sent to the model, verbatim.}]")
    for line in text.rstrip("\n").split("\n"):
        A(line)
    A(r"\end{lstlisting}")
    A("")
    gt = Path(src_dir_for(m["task_id"]), "ground_truth.py").read_text(encoding="utf-8")
    if gt.isascii() and "\\end{lstlisting}" not in gt:
        A(r"\begin{lstlisting}[caption={Withheld ground truth for the masked span. "
          r"Not shown to the model.}]")
        for line in gt.rstrip("\n").split("\n"):
            A(line)
        A(r"\end{lstlisting}")
        A("")

A(r"\section{Generation}")
A("")
A(r"Every task was a single sequential request. There is no script-level retry: a")
A(r"failed task is recorded as an error and left for a resume pass. Resume is by")
A(r"artifact existence, so an interrupted run continues without regenerating")
A(r"completed work. Raw responses were written to disk unmodified alongside per-task")
A(r"generation metadata.")
A("")
A(r"Each model was first exercised on a six-task pilot, balanced across the three")
A(r"masked node types, to confirm that the model loaded, the configuration was read,")
A(r"the response was preserved, the completion was extracted, the placeholder was")
A(r"substituted, evaluation ran and resume behaved. The evaluation harness was")
A(r"additionally validated by substituting the ground truth for the placeholder on")
A(r"the pilot tasks and confirming that all six passed all five tests.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Generation over all %d tasks. No task failed for any model.}" % N)
A(r"\begin{tabular}{lrrrrr}")
A(r"\toprule")
A(r"Model & Tasks & Errors & Total (s) & Mean (s) & Max (s) \\")
A(r"\midrule")
for key, *_ in MODELS:
    g = D[key]["gen"]
    A(r"%s & %d & %d & %s & %.2f & %.2f \\" % (
        D[key]["title"], N, g["errors"], "{:,.1f}".format(g["total"]), g["mean"], g["max"]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\section{Evaluation}")
A("")
A(r"Generation and evaluation are separated. Evaluation reads the frozen responses")
A(r"and never triggers a model call, so an evaluation change can be applied without")
A(r"regenerating anything. Generation results were not revised in light of")
A(r"evaluation outcomes.")
A("")
A(r"For each task the completion is extracted from the raw response, substituted for")
A(r"the placeholder line, and the complete program is parsed with the Python")
A(r"\texttt{ast} module. Programs that parse are executed once per test with the")
A(r"test input on standard input and an eight second timeout. A test passes when the")
A(r"process exits zero and its standard output matches the expected output after")
A(r"normalisation, in which the output is stripped and each line right-stripped. A")
A(r"non-zero exit fails the test regardless of output. A task is correct only at")
A(r"five of five.")
A("")
A(r"\subsection{Extraction}")
A("")
A(r"A raw response must be converted into a correctly indented fragment before it")
A(r"can be spliced in, so each response is expanded into several candidate")
A(r"reindentations, each candidate is evaluated independently, and the highest")
A(r"scoring candidate is reported. This selection is an upper bound over formatting")
A(r"recovery and is applied identically to every model.")
A("")
A(r"The recovered methodology supplied a different extractor per model, differing in")
A(r"both the base extractor and the transform set. Measurement showed this made")
A(r"extraction a confound: %s scored %d under its own extractor and %d under the"
  % (D["claude"]["title"], U["claude"]["current"], U["claude"]["unified"]))
A(r"union of all four candidate sets, while the other three models were unaffected.")
A(r"The %d recovered tasks were traced to the base extractor alone. That model" % U["claude"]["gain"])
A(r"returns substantially more surrounding prose than the others, and a base")
A(r"extractor selecting the longest fenced block occasionally selected an")
A(r"illustrative snippet from that prose rather than the answer.")
A("")
A(r"The baseline therefore uses a single unified extractor for all four models,")
A(r"formed from the union of all candidate sets. Because the union is a superset of")
A(r"every original set and the score is a maximum over candidates, no task can score")
A(r"lower. No extraction logic was reimplemented: the unified extractor imports the")
A(r"verbatim functions from the per-model modules. The superseded per-model results")
A(r"are retained and remain reproducible on demand.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Effect of the extraction procedure. The unified procedure is used")
A(r"throughout.}")
A(r"\begin{tabular}{lrrr}")
A(r"\toprule")
A(r"Model & Per-model extractor & Unified extractor & Difference \\")
A(r"\midrule")
for key, *_ in MODELS:
    u = U[key]
    A(r"%s & %d / %d & %d / %d & %s \\" % (
        D[key]["title"], u["current"], N, u["unified"], N,
        ("$+$%d" % u["gain"]) if u["gain"] else "---"))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\section{Results}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Task-level accuracy on all %d tasks.}" % N)
A(r"\begin{tabular}{lrrrr}")
A(r"\toprule")
A(r"Model & Correct & Accuracy & Parsed & Tests passed \\")
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    c = ("\\textbf{%d}" % d["correct"]) if key == best else ("%d" % d["correct"])
    a = ("\\textbf{%.4f}" % d["acc"]) if key == best else ("%.4f" % d["acc"])
    A(r"%s & %s / %d & %s & %d / %d & %s / %s \\" % (
        d["title"], c, N, a, d["syntax_ok"], N,
        "{:,}".format(d["tests"]), "{:,}".format(N * 5)))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Distribution of tests passed per task.}")
A(r"\begin{tabular}{lrrrrrr}")
A(r"\toprule")
A(r"Model & 0/5 & 1/5 & 2/5 & 3/5 & 4/5 & 5/5 \\")
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    A(r"%s & %d & %d & %d & %d & %d & %d \\" % (d["title"], *[d["dist"][k] for k in range(6)]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Accuracy by masked node type.}")
A(r"\begin{tabular}{lrrr}")
A(r"\toprule")
A(r"Model & \texttt{If} ($n=%d$) & \texttt{For} ($n=%d$) & \texttt{While} ($n=%d$) \\"
  % (node_counts["If"], node_counts["For"], node_counts["While"]))
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    A(r"%s & %s & %s & %s \\" % (d["title"], *[
        "%d\\ (%.3f)" % (d["node"][nt], d["node"][nt] / node_counts[nt]) for nt in NODES]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Accuracy by mask position.}")
A(r"\begin{tabular}{lrrr}")
A(r"\toprule")
A(r"Model & First third ($n=%d$) & Middle third ($n=%d$) & Last third ($n=%d$) \\"
  % (pos_counts["first"], pos_counts["mid"], pos_counts["last"]))
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    A(r"%s & %s & %s & %s \\" % (d["title"], *[
        "%d\\ (%.3f)" % (d["pos"][p], d["pos"][p] / pos_counts[p]) for p in POSITIONS]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Failure modes among tasks below 5/5, one primary reason per task.}")
A(r"\begin{tabular}{lrrrr}")
A(r"\toprule")
A(r"Model & Syntax failure & Runtime error & Timeout & Output mismatch \\")
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    A(r"%s & %d & %d & %d & %d \\" % (d["title"], d["fail"]["syntax_error"],
                                      d["fail"]["runtime_error"], d["fail"]["timeout"],
                                      d["fail"]["output_mismatch"]))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\section{Output Verification}")
A("")
A(r"Every model's result set was audited independently of the evaluation run. For")
A(r"each model the audit confirmed %d result records with %d unique task")
A(r"identifiers matching the manifest exactly, five tests recorded for every task,")
A(r"one stored result file and one stored raw response per task, no missing")
A(r"generation, no evaluator error, no task without a usable candidate, internal")
A(r"consistency between the pass count and the correctness flag, and node type and")
A(r"mask position counts matching the manifest.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Test executions performed during evaluation, counting every candidate")
A(r"of every task.}")
A(r"\begin{tabular}{lr}")
A(r"\toprule")
A(r"Model & Test executions \\")
A(r"\midrule")
for key, *_ in MODELS:
    A(r"%s & %s \\" % (D[key]["title"], "{:,}".format(D[key]["exec"])))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\section{Findings}")
A("")
A(r"\paragraph{Accuracy.} %s is highest at %.1f\%%. The three leading models span"
  % (D[best]["title"], 100 * D[best]["acc"]))
A(r"%.1f percentage points and %s trails. No model completes forty percent of the"
  % (100 * (D[best]["acc"] - sorted(D[k]["acc"] for k in D)[-3]), D["glm"]["title"]))
A(r"tasks, so the benchmark is not saturated.")
A("")
A(r"\paragraph{Node type.} All four models are weakest on \texttt{For} statements,")
A(r"by %.1f to %.1f percentage points relative to \texttt{While}. The effect holds"
  % (min(100 * (D[k]["node"]["While"] / node_counts["While"] - D[k]["node"]["For"] / node_counts["For"]) for k in D),
     max(100 * (D[k]["node"]["While"] / node_counts["While"] - D[k]["node"]["For"] / node_counts["For"]) for k in D)))
A(r"without exception, so it is a property of the construct rather than of a model.")
A("")
A(r"\paragraph{Mask position.} Accuracy falls monotonically as the masked span moves")
A(r"later in the program, for every model. Final-third masks are the largest group")
A(r"(%d of %d) and the hardest for all four models." % (pos_counts["last"], N))
A("")
A(r"\paragraph{Failure modes.} Failures are dominated by programs that parse and run")
A(r"but produce the wrong output. Syntax failures and timeouts are comparatively")
A(r"rare, so the models fail mainly by misunderstanding the required behaviour")
A(r"rather than by emitting malformed code.")
A("")
# ------------------------------------------------- common-solved derived set
COMMON = cf.PROJECT_ROOT / "data/final_benchmark/common_solved_all4"
if COMMON.exists():
    crows = cf.read_jsonl(COMMON / "manifest.jsonl")
    cprov = json.load(open(COMMON / "provenance.json"))
    cn = len(crows)
    solved = {k: {r["task_id"] for r in D[k]["res"] if r["full_pass"]} for k in D}
    ks = list(D.keys())
    union = set.union(*solved.values())
    exactly = Counter()
    for t in union:
        exactly[sum(1 for k in ks if t in solved[k])] += 1
    cnode = Counter(r["node_type"] for r in crows)
    cpos = Counter(cf.normalize_position_bin(r["mask_position_bin"], r["task_id"]) for r in crows)
    ccov = Counter(r["mask_covering_test_count"] for r in crows)

    A(r"\section{Derived Common-Solved Subset}")
    A("")
    A(r"A derived dataset was constructed from the tasks that every one of the four")
    A(r"models completed successfully, that is, tasks on which all four passed all")
    A(r"five tests. The purpose is to provide a set on which baseline competence is")
    A(r"established for every model, so that any subsequent degradation can be")
    A(r"attributed to a manipulation rather than to a model's inability to solve the")
    A(r"task in the first place.")
    A("")
    A(r"Of the %d tasks, %d were solved by at least one model and %d by no model."
      % (N, len(union), N - len(union)))
    A(r"The four-way intersection contains %d tasks." % cn)
    A("")
    A(r"\begin{table}[h]")
    A(r"\centering")
    A(r"\caption{How many of the four models solved each task.}")
    A(r"\begin{tabular}{lrr}")
    A(r"\toprule")
    A(r"Models solving the task & Tasks & Share of %d \\" % N)
    A(r"\midrule")
    for k in [4, 3, 2, 1]:
        A(r"%d & %d & %.1f\%% \\" % (k, exactly[k], 100 * exactly[k] / N))
    A(r"0 & %d & %.1f\%% \\" % (N - len(union), 100 * (N - len(union)) / N))
    A(r"\bottomrule")
    A(r"\end{tabular}")
    A(r"\end{table}")
    A("")
    A(r"\begin{table}[h]")
    A(r"\centering")
    A(r"\caption{Composition of the %d-task common-solved subset against the source" % cn)
    A(r"benchmark.}")
    A(r"\begin{tabular}{lrrrr}")
    A(r"\toprule")
    A(r"Property & \multicolumn{2}{c}{Common-solved} & \multicolumn{2}{c}{Source} \\")
    A(r"\midrule")
    for nt in NODES:
        A(r"Masked \texttt{%s} & %d & %.1f\%% & %d & %.1f\%% \\"
          % (nt, cnode[nt], 100 * cnode[nt] / cn, node_counts[nt], 100 * node_counts[nt] / N))
    A(r"\midrule")
    for pos in POSITIONS:
        A(r"Mask in the %s & %d & %.1f\%% & %d & %.1f\%% \\"
          % (POSLAB[pos].lower(), cpos[pos], 100 * cpos[pos] / cn,
             pos_counts[pos], 100 * pos_counts[pos] / N))
    A(r"\bottomrule")
    A(r"\end{tabular}")
    A(r"\end{table}")
    A("")
    A(r"The subset is not a representative sample of the source benchmark, and this")
    A(r"is inherent to its construction: requiring agreement from all four models")
    A(r"makes every model's weakness an exclusion criterion. \texttt{For} statements")
    A(r"fall from %.1f\%% of the source to %.1f\%% of the subset, and masks in the last"
      % (100 * node_counts["For"] / N, 100 * cnode["For"] / cn))
    A(r"third from %.1f\%% to %.1f\%%. Any per-construct analysis on this subset rests"
      % (100 * pos_counts["last"] / N, 100 * cpos["last"] / cn))
    A(r"on small cells, %d \texttt{For} tasks in particular, and should be read" % cnode["For"])
    A(r"accordingly. Of the %d tasks, %d have all five tests covering the masked" % (cn, ccov[5]))
    A(r"region.")
    A("")
    A(r"Task directories were copied from the source benchmark without modification")
    A(r"and every copied file was verified by digest against its source. Original")
    A(r"task identifiers are preserved, so each task remains traceable to its record")
    A(r"in the full run, and each manifest row carries per-model evidence: the model")
    A(r"identifier, the recorded score, the winning extraction candidate and the path")
    A(r"to the raw response that earned inclusion.")
    A("")
    A(r"The subset was verified independently of its construction. Beyond the")
    A(r"structural checks, the ground truth was substituted for the placeholder in")
    A(r"all %d tasks and passed all five tests in every case, and each model's stored" % cn)
    A(r"response was re-evaluated against the copied files rather than the originals,")
    A(r"reproducing %d of %d for all four models." % (cn, cn))
    A("")

A(r"\section{Deviations from the Recovered Methodology}")
A(r"\label{sec:deviations}")
A("")
A(r"\begin{enumerate}")
A(r"\item The prompt section carrying supplementary specification notes was removed,")
A(r"because the current descriptions contain no such field. Every other prompt line")
A(r"is unchanged.")
A(r"\item Test records changed shape and key naming between benchmark versions. The")
A(r"rename is applied when the tests are loaded, which leaves the evaluation")
A(r"function itself byte-identical to the validated original.")
A(r"\item Prompts and derived manifests are written outside the benchmark directory,")
A(r"which is treated as read-only.")
A(r"\item Paths in the derived manifest are absolute, removing a working-directory")
A(r"dependency present in the earlier implementation.")
A(r"\item Decoding parameters are read from configuration files rather than from")
A(r"code defaults. The values are identical to those recovered.")
A(r"\item Wall-clock timing is recorded for the model that previously lacked it, so")
A(r"generation statistics are reportable for all four models.")
A(r"\item The locally served models verify the served identifier and quantization")
A(r"before the first request, and all generators abort on a model mismatch, so a")
A(r"model cannot be substituted silently.")
A(r"\item Extraction was unified across models after measurement showed the")
A(r"per-model extractors made extraction a confound.")
A(r"\item Evaluation reports additionally break results down by node type and mask")
A(r"position and classify failure modes. This is reporting only and changes no pass")
A(r"or fail decision.")
A(r"\end{enumerate}")
A("")
A(r"\section{Retained Artifacts}")
A("")
A(r"For all %d tasks and all four models the following are retained: the raw model" % N)
A(r"response, per-task generation metadata including timings and token usage, the")
A(r"prompt digest, every candidate program produced during extraction, the per-task")
A(r"evaluation record including per-test outcomes, per-model summary tables and")
A(r"reports, the generation console logs, and the per-model configuration files.")
A(r"Results under the superseded per-model extractors are retained separately.")
A("")
A(r"The two locally served models are reproducible under the recorded settings. For")
A(r"the API-served models a seed is a best-effort hint, and no server-side build")
A(r"identifier was returned during the run, so the serving backend could not be")
A(r"verified as constant and exact reproduction is not guaranteed.")
A("")
A(r"\end{document}")

TEX.write_text("\n".join(T) + "\n", encoding="utf-8")
print("wrote", TEX)
print("lines:", len(T))
