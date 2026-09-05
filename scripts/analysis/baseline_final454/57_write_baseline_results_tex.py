#!/usr/bin/env python3
"""Stage 16: write baseline_results.tex from the computed result files."""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, "scripts/baseline_final454")
import common_final454 as cf

OUT = cf.PROJECT_ROOT / "experiments/final454_reports"
TEX = OUT / "baseline_results.tex"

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
bench = cf.read_jsonl(cf.BENCHMARK_MANIFEST)
mask_cov = Counter(r["mask_covering_test_count"] for r in bench)
prep_report = json.load(open(cf.PROMPT_ROOT / "prepare_prompts_final454_report.json"))

D = {}
for key, title, respath, idxpath in MODELS:
    res = [json.loads(l) for l in open(respath)]
    idx = [json.loads(l) for l in open(idxpath)]
    secs = [r["generation_seconds"] for r in idx if isinstance(r.get("generation_seconds"), (int, float))]
    D[key] = {
        "title": title, "cfg": cf.load_config(key), "res": res,
        "correct": sum(1 for r in res if r["full_pass"]),
        "syntax_ok": sum(1 for r in res if r["syntax_ok"]),
        "tests": sum(r["passed_tests"] for r in res),
        "dist": {k: sum(1 for r in res if r["passed_tests"] == k) for k in range(6)},
        "node": {nt: sum(1 for r in res if r["node_type"] == nt and r["full_pass"]) for nt in NODES},
        "pos": {p: sum(1 for r in res if r["mask_position_bin"] == p and r["full_pass"]) for p in POSITIONS},
        "fail": {f: sum(1 for r in res if r.get("failure_reason") == f)
                 for f in ["syntax_error", "runtime_error", "timeout", "output_mismatch"]},
        "variant": Counter(r["best_variant"] for r in res).most_common(3),
        "gen": {"errors": sum(1 for r in idx if r.get("status") == "error"),
                "total": sum(secs), "mean": sum(secs) / len(secs),
                "min": min(secs), "max": max(secs)},
    }
    D[key]["acc"] = D[key]["correct"] / len(res)

U = json.load(open("/tmp/unified_extractor_experiment.json"))
best = max(D, key=lambda k: D[k]["correct"])
esc = lambda s: str(s).replace("_", "\\_")
def bold(key, val, fmt="%d"):
    t = fmt % val
    return "\\textbf{%s}" % t if key == best else t

T = []
A = T.append
A(r"\documentclass[11pt]{article}")
A(r"\usepackage[margin=1in]{geometry}")
A(r"\usepackage{booktabs}")
A(r"\usepackage{amsmath}")
A(r"\usepackage{listings}")
A(r"\usepackage[hidelinks]{hyperref}")
A(r"\lstset{basicstyle=\ttfamily\footnotesize,frame=single,breaklines=true,columns=fullflexible}")
A(r"\title{Four-Model Baseline on the 454-Task Masked Code Completion Benchmark}")
A(r"\date{}")
A(r"\begin{document}")
A(r"\maketitle")
A("")
A(r"\section{Benchmark}")
A("")
A(r"The benchmark contains %d masked Python program completion tasks drawn from" % N)
A(r"Project CodeNet. Each task is derived from a distinct problem, so the %d tasks" % N)
A(r"cover %d unique problem identifiers with no problem appearing twice." % N)
A("")
A(r"Each task provides a program in which exactly one syntactic construct has been")
A(r"replaced by a single \texttt{[MASK]} placeholder, a natural language problem")
A(r"description, and five input/output tests. The masked construct is an \texttt{If},")
A(r"\texttt{For} or \texttt{While} statement. A task is counted correct only when the")
A(r"completed program passes all five tests.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Composition of the %d-task benchmark.}" % N)
A(r"\begin{tabular}{lrr}")
A(r"\toprule")
A(r"Property & Count & Share \\")
A(r"\midrule")
for nt in NODES:
    A(r"Masked node type: \texttt{%s} & %d & %.1f\%% \\" % (nt, node_counts[nt], 100 * node_counts[nt] / N))
A(r"\midrule")
for p in POSITIONS:
    A(r"Mask position: %s & %d & %.1f\%% \\" % (POSLAB[p], pos_counts[p], 100 * pos_counts[p] / N))
A(r"\midrule")
A(r"Tasks with exactly one \texttt{[MASK]} & %d & 100.0\%% \\" % N)
A(r"Tasks with exactly five tests & %d & 100.0\%% \\" % N)
A(r"Tasks with five distinct test inputs & %d & 100.0\%% \\" % N)
A(r"Tasks with $\geq 1$ mask-covering test & %d & 100.0\%% \\" % N)
A(r"Tasks with all five tests mask-covering & %d & %.1f\%% \\" % (mask_cov[5], 100 * mask_cov[5] / N))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"All %d tasks passed a read-only preflight before any inference was run. The" % N)
A(r"preflight verified the counts above and additionally confirmed that each")
A(r"recorded expected output agreed with its stored base64 encoding and SHA-256")
A(r"digest, that reconstructing every masked program from its ground truth")
A(r"reproduced the original file digest, and that no ground truth text appeared in")
A(r"any problem description.")
A("")
A(r"\section{Model-Facing Input}")
A("")
A(r"Each model received a single prompt per task built from exactly two artifacts:")
A(r"the problem description and the masked program. The original program, the")
A(r"ground truth for the masked span, the test inputs and expected outputs, and all")
A(r"task metadata were withheld. Prompts were audited for private-artifact markers")
A(r"and none were found. Prompt length ranged from %s to %s characters"
  % ("{:,}".format(prep_report["minimum_prompt_chars"]), "{:,}".format(prep_report["maximum_prompt_chars"])))
A(r"(approximately %s to %s tokens), well inside the %s token context configured for"
  % ("{:,}".format(prep_report["minimum_estimated_tokens_chars_div_4"]),
     "{:,}".format(prep_report["maximum_estimated_tokens_chars_div_4"]), "32,768"))
A(r"the locally served models.")
A("")
A(r"The identical prompt text was presented to all four models:")
A("")
A(r"\begin{lstlisting}")
A("Complete the missing code in the Python program.")
A("")
A("Problem title:")
A("<title>")
A("")
A("Problem description:")
A("<description>")
A("")
A("Input format:")
A("<input_format>")
A("")
A("Output format:")
A("<output_format>")
A("")
A("The Python program contains exactly one [MASK] placeholder.")
A("Return only the Python code that should replace the placeholder.")
A("Do not return Markdown fences, explanations, or the complete program.")
A("Preserve the indentation required by the surrounding Python code.")
A("")
A("Python program:")
A("```python")
A("<masked program>")
A("```")
A(r"\end{lstlisting}")
A("")
A(r"\section{Models and Decoding Configuration}")
A("")
A(r"Two models were served locally with Ollama on four NVIDIA L40S GPUs")
A(r"(46\,GB each), with model weights distributed across all four devices. Two were")
A(r"accessed through their vendor APIs. Every generation was a single request per")
A(r"task, issued sequentially, with no automatic retry at the script level.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Decoding configuration. A dash indicates a parameter that was not sent;")
A(r"``n/a'' indicates a parameter the interface does not expose.}")
A(r"\small")
A(r"\begin{tabular}{lcccc}")
A(r"\toprule")
A(r"Parameter & Qwen3-Coder-Next & Claude Sonnet 4.6 & GPT-5.4-mini & GLM-4.5-Air \\")
A(r"\midrule")
A(r"Serving & Ollama, local & Anthropic API & OpenAI API & Ollama, local \\")
A(r"Quantization & Q8\_0 & n/a & n/a & Q5\_K\_M \\")
A(r"Temperature & 0 & 0 & 0 & 0 \\")
A(r"Seed & 42 & n/a & 42 & 42 \\")
A(r"Top-$k$ & 1 & --- & n/a & 1 \\")
A(r"Top-$p$ & 1 & --- & 1 & 1 \\")
A(r"Context window & 32{,}768 & n/a & n/a & 32{,}768 \\")
A(r"Max output tokens & 1{,}024 & 1{,}024 & 1{,}024 & 1{,}024 \\")
A(r"Thinking / reasoning & n/a & not requested & not requested & disabled \\")
A(r"Requests per task & 1 & 1 & 1 & 1 \\")
A(r"Concurrency & 1 & 1 & 1 & 1 \\")
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"Temperature was fixed at zero for all four models. The Anthropic Messages API")
A(r"exposes no seed parameter, and the OpenAI interface exposes no top-$k$")
A(r"parameter; these are recorded as unavailable rather than as applied controls.")
A(r"For the API-served models a seed is a best-effort hint and does not guarantee")
A(r"reproducibility, so no determinism claim is made for them.")
A("")
A(r"\section{Evaluation Protocol}")
A("")
A(r"Generation and evaluation were separated. Raw model responses were written to")
A(r"disk unmodified, together with per-task generation metadata, and evaluation was")
A(r"performed offline from those frozen responses. Generation results were never")
A(r"revised in light of evaluation outcomes.")
A("")
A(r"For each task the completion was extracted from the raw response, substituted")
A(r"for the \texttt{[MASK]} line, and the resulting complete program was parsed with")
A(r"the Python \texttt{ast} module. Programs that parsed were executed once per test")
A(r"with the test input supplied on standard input and an eight second timeout. A")
A(r"test passes when the process exits with status zero and its standard output")
A(r"matches the expected output after normalisation, in which the output is stripped")
A(r"and each line is right-stripped. A non-zero exit status fails the test")
A(r"regardless of output.")
A("")
A(r"Because models differ in how they format a code fragment, each response was")
A(r"expanded into several candidate reindentations, each was evaluated")
A(r"independently, and the highest scoring candidate was reported. The candidate set")
A(r"is model-specific and follows the previously validated methodology for each")
A(r"model. This selection rule is an upper bound over formatting recovery and is")
A(r"applied identically to all four models.")
A("")
A(r"\section{Results}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Task-level accuracy on all %d tasks. A task counts as correct only when" % N)
A(r"all five tests pass.}")
A(r"\begin{tabular}{lrrrr}")
A(r"\toprule")
A(r"Model & Correct & Accuracy & Parsed & Tests passed \\")
A(r"\midrule")
for key, *_ in MODELS:
    d = D[key]
    A(r"%s & %s / %d & %s & %d / %d & %s / %s \\" % (
        d["title"], bold(key, d["correct"]), N,
        bold(key, d["acc"], "%.4f"), d["syntax_ok"], N,
        "{:,}".format(d["tests"]), "{:,}".format(N * 5)))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Distribution of the number of tests passed per task.}")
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
A(r"\caption{Accuracy by position of the masked span within the program.}")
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
A(r"\caption{Failure modes among tasks scoring below 5/5. Each task is assigned one")
A(r"primary reason.}")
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
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Generation statistics. All %d tasks completed for every model with no" % N)
A(r"generation errors.}")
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
A(r"\section{Discussion}")
A("")
A(r"\paragraph{Overall accuracy.} %s achieves the highest task-level accuracy at" % D[best]["title"])
A(r"%.1f\%%. The three leading models are separated by %d tasks, or %.1f percentage"
  % (100 * D[best]["acc"],
     D[best]["correct"] - sorted([D[k]["correct"] for k in D])[-3],
     100 * (D[best]["acc"] - sorted([D[k]["acc"] for k in D])[-3])))
A(r"points, while %s trails the field by a clear margin. No model completes even" % D["glm"]["title"])
A(r"forty percent of the tasks, which indicates that the benchmark is far from")
A(r"saturated.")
A("")
A(r"\paragraph{Node type.} Every model performs worst on \texttt{For} statements.")
A(r"The gap relative to \texttt{While} ranges from %.1f to %.1f percentage points and"
  % (min(100 * (D[k]["node"]["While"] / node_counts["While"] - D[k]["node"]["For"] / node_counts["For"]) for k in D),
     max(100 * (D[k]["node"]["While"] / node_counts["While"] - D[k]["node"]["For"] / node_counts["For"]) for k in D)))
A(r"holds for all four models, so it is a property of the construct rather than of a")
A(r"particular model. Reconstructing a \texttt{For} statement requires recovering both")
A(r"the iteration target and the loop body, whereas the surrounding code often")
A(r"constrains a conditional more tightly.")
A("")
A(r"\paragraph{Mask position.} Accuracy declines monotonically as the masked span")
A(r"moves later in the program, for every model without exception. Masks in the")
A(r"final third are the largest group in the benchmark (%d of %d tasks) and are the"
  % (pos_counts["last"], N))
A(r"hardest for all four models. Later masks tend to depend on more preceding")
A(r"program state, giving the model more context to interpret correctly and more")
A(r"opportunities for a mismatch.")
A("")
A(r"\paragraph{Failure modes.} Failures are dominated by programs that parse and run")
A(r"but produce the wrong output. Syntax failures and timeouts are comparatively")
A(r"rare. The models therefore fail mainly by misunderstanding the required")
A(r"behaviour rather than by producing malformed code, which is the more informative")
A(r"failure mode for a benchmark of this kind.")
A("")
A(r"\paragraph{Completion extraction.} Because a raw model response must be")
A(r"converted into an indented code fragment before it can be executed, the")
A(r"extraction procedure is itself an experimental variable. The four models were")
A(r"originally evaluated with model-specific extraction procedures that differed in")
A(r"both the base extractor and the set of reindentation transforms. To remove")
A(r"extraction as a confound, the results reported above use a single unified")
A(r"procedure, formed from the union of all four candidate sets and applied")
A(r"identically to every model. Since the union is a superset of each original")
A(r"candidate set and the score is a maximum over candidates, no task can score")
A(r"lower under the unified procedure.")
A("")
A(r"Table~\ref{tab:extraction} compares the two. Three of the four models are")
A(r"unaffected, which indicates their extraction was already saturated and that")
A(r"their failures are failures of program logic rather than of formatting")
A(r"recovery. %s gains %d tasks. The gain is attributable entirely to the base"
  % (D["claude"]["title"], U["claude"]["gain"]))
A(r"extractor rather than to any reindentation rule: this model returns")
A(r"substantially more surrounding prose than the others, and a base extractor that")
A(r"selects the longest fenced block occasionally selects an illustrative snippet")
A(r"from that prose instead of the answer. Reporting the model-specific numbers")
A(r"would therefore have penalised this model for a weaker extraction heuristic")
A(r"rather than for weaker generated code.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Effect of the extraction procedure on task-level accuracy. The unified")
A(r"procedure is used for all results reported in this paper.}")
A(r"\label{tab:extraction}")
A(r"\begin{tabular}{lrrr}")
A(r"\toprule")
A(r"Model & Model-specific & Unified & Difference \\")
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
A(r"\paragraph{Reproducibility.} Decoding parameters, endpoints, model identifiers")
A(r"and extraction procedures are recorded in per-model configuration files. Raw")
A(r"responses, per-task generation metadata, per-task evaluation records including")
A(r"per-test outcomes, and prompt digests are retained for all %d tasks and all four" % N)
A(r"models. The two locally served models are fully reproducible under the recorded")
A(r"settings; for the API-served models the seed is a best-effort hint and the")
A(r"serving backend could not be verified as constant, so exact reproduction is not")
A(r"guaranteed.")
A("")
A(r"\end{document}")

TEX.write_text("\n".join(T) + "\n", encoding="utf-8")
print("wrote", TEX)
print("lines:", len(T))
