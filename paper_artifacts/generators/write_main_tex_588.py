#!/usr/bin/env python3
"""Writes paper/main.tex (596-problem differential-testing benchmark report) from results/final588_tables.json.
Run scripts/final_tables_596.py first. Usage: python write_main_tex.py"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2] / "benchmark" / "results"  # original run used a local results folder; edit if needed
T = json.loads((ROOT / "results" / "final588_tables.json").read_text())
FAMS = ["claude", "qwen", "gpt", "glm"]  # table order: by accuracy
J = T["judge"]; FAMS = sorted(FAMS, key=lambda f: -J[f]["correct"])
N = T["n_bench"]; NALL = T["n_all"]
def n(x): return f"{x:,}"
def p(a, b): return f"{100.0 * a / b:.1f}"
def frac(t): return f"{t[0]}/{t[1]}"
def pc(t): return f"{t[0]} ({p(t[0], t[1])}\\%)"
F = T["funnel"]; CB = T["composition_bench"]; CA = T["composition_all"]; CE = T["composition_excluded"]; I = T["inputs"]; M = T["mutation"]; X = T["cross"]; S = T["seed_check_bench"]
dead = F.get("accepted strategy, mask never executed (declared unreachable)", 0) + F.get("accepted strategy, mask never executed (not declared)", 0)
gcd = F.get("rejected strategy: original program fails in the execution environment (fractions.gcd removed in Python 3.9)", 0)
mod = F.get("rejected strategy: original program fails in the execution environment (missing module)", 0)
oth = F.get("rejected strategy: original program fails in the execution environment (other error)", 0)
unrun = gcd + mod + oth
lowclean = F.get("rejected strategy: <80% of drawn inputs run cleanly", 0) + F.get("rejected strategy: no drawn input reaches the mask", 0) + F.get("rejected strategy: other", 0)
lt200 = T["few_inputs"]; n200 = I["kept_all_200"]
assert N + dead + unrun + lowclean + len(lt200) == NALL, (N, dead, unrun, lowclean, len(lt200))
KS = ["5", "10", "20", "50", "100", "200"]
best = FAMS[0]
L = []
A = L.append
A(r"""\documentclass{article}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{xcolor}
\title{A Differential-Testing Benchmark for Masked-Program Completion:\\ """ + n(N) + r""" CodeNet Programs with Generated Covering Inputs}
\author{Working document}
\date{\today}
\begin{document}
\maketitle

\begin{abstract}
We evaluate fill-in-the-middle code completion by behaviour: a completion is correct when the completed program prints the same output as the original program on every input of a per-task input set that is guaranteed to execute the masked region. Starting from """ + n(NALL) + r""" one-per-problem Project CodeNet programs, each with one masked \texttt{if}, \texttt{for} or \texttt{while} statement, Claude Opus 5.5 wrote a Hypothesis input generator per program; inputs were drawn, traced and kept only when they reach the masked lines; the strength of each input set was measured with mutation testing. The procedure yields a benchmark of """ + n(N) + r""" problems, each with 200 inputs that execute the masked region. Four completion models were judged on it: """ + ", ".join(f"{J[f]['name']} {J[f]['correct']}/{N} ({J[f]['acc']}\\%)" for f in FAMS) + r""". The remaining """ + n(dead) + r""" programs of the pool have masked regions that never execute (dead code), """ + n(unrun) + r""" do not run in a current Python, """ + n(lowclean) + r""" had no acceptable generator, and """ + str(len(lt200)) + r""" reached fewer than 200 covering inputs within 10,000 draws.
\end{abstract}

\section{Motivation}
A model completion of a masked program is correct when the completed program behaves like the original program. Program equivalence is undecidable in general, so every practical check is testing: the two programs are executed on many inputs and their outputs compared (differential testing \cite{difftest}). The strength of such a check depends on how many inputs are used and on whether those inputs exercise the code that was masked. EvalPlus \cite{evalplus} showed for HumanEval and MBPP that expanding small hand-written test sets by one to two orders of magnitude through mutation of seed inputs and differential execution against the reference solution lowers the measured pass rate of every evaluated model; AlphaCode \cite{alphacode} likewise generated additional tests by mutating existing inputs. We adopt the same principle for fill-in-the-middle programs that read standard input and print standard output, with two additions that matter for masked regions: every kept input is verified by tracing to execute at least one masked line, and the detection power of every input set is measured by mutation testing of the masked region.

Project CodeNet ships one sample input/output pair per problem, and hand-written tests for """ + n(NALL) + r""" programs are not feasible. Generated inputs make the whole output of the construction pipeline usable without hand-written tests, and they also reveal which masked regions cannot be checked behaviourally at all.

\section{From the """ + n(NALL) + r"""-program pool to the """ + n(N) + r"""-problem benchmark}
\label{sec:data}
\subsection{The pool}
The pool is the Stage~3 output of the benchmark construction: one source program per CodeNet problem after the AST, length (100--500 lines), eleven-category and mask-validity filters. Each program carries exactly one masked region, an \texttt{if}, \texttt{for} or \texttt{while} statement of 10--20 lines. Composition: If """ + str(CA["node_type"]["If"]) + r""", For """ + str(CA["node_type"]["For"]) + r""", While """ + str(CA["node_type"]["While"]) + r"""; program length """ + str(CA["loc_min"]) + "--" + str(CA["loc_max"]) + r""" lines (median """ + str(int(CA["loc_median"])) + r""").

\paragraph{Problem statements.} The model-facing description is the official Project CodeNet problem statement, re-extracted from the corpus without truncation and with the problem title where the page provides one. 79 statements contain Japanese text; 76 of them were translated to English with Claude Opus 5.5 (effort high; 106,406 input and 75,702 output tokens, about \$1.94); the remaining 3 are English statements with a few Japanese characters that belong to the problem content. All """ + n(NALL) + r""" prompts use the same fixed template: an instruction line, the title and statement, the instruction to return only the code replacing the placeholder, and the masked program in a code block.

\paragraph{Sample inputs.} CodeNet ships one sample input/output pair per problem; it exists for 1,182 of the """ + n(NALL) + r""" problems. Running every original program on its sample in the execution environment of Section~\ref{sec:env} gives: """ + str(T["seed_check_all"].get("ok_match", 0)) + r""" reproduce the official sample output, """ + str(T["seed_check_all"].get("ok_mismatch", 0)) + r""" run but print something else (output formatting, problems with several accepted answers, or wrong programs), """ + str(T["seed_check_all"].get("error", 0)) + r""" raise an exception, """ + str(T["seed_check_all"].get("timeout", 0)) + r""" exceed the time limit and """ + str(T["seed_check_all"].get("no_seed", 0)) + r""" have no sample.

\subsection{Construction funnel}
Table~\ref{tab:funnel} shows how the pool reduces to the benchmark. Four classes of programs drop out.
\begin{itemize}
\item \textbf{Dead masked regions} (""" + n(dead) + r""" programs). The input generator (Section~\ref{sec:gen}) declared the masked region unreachable, and none of 10,000 drawn and traced inputs executed it. These are typically helper functions that are never called, alternative solutions left in the file, or code after an unconditional return. """ + str(T["seed_check_excluded"].get("ok_match", 0)) + r""" of the excluded programs reproduce the official sample output, so most of them are working programs with dead regions. A completion of a dead region has no observable effect: any syntactically valid completion is behaviourally correct, and a behavioural check cannot distinguish completions. These programs are therefore excluded rather than counted as solved.
\item \textbf{Programs that do not run in a current Python} (""" + n(unrun) + r""" programs). """ + str(gcd) + r""" import \texttt{fractions.gcd}, removed in Python 3.9; """ + str(mod) + r""" import a module that is not available (user modules, \texttt{\_\_future\_\_} misuse); """ + str(oth) + r""" raise another exception on every input. These could be recovered with compatibility shims; this version does not.
\item \textbf{No acceptable generator} (""" + n(lowclean) + r""" programs). After one repair round fewer than 80\% of the drawn inputs ran cleanly on the original program.
\item \textbf{Fewer than 200 covering inputs} (""" + str(len(lt200)) + r""" programs). The generator was accepted and some inputs reach the masked region, but after 10,000 draws fewer than 200 distinct covering inputs were found: """ + ", ".join(f"{q[0]} ({q[1]})" for q in lt200) + r""" (covering inputs in parentheses). The masked lines of these programs execute only on rare inputs. To keep every benchmark problem at the same test strength they are excluded; their completions were judged and the verdicts are kept in the result files but not counted.
\end{itemize}

\begin{table}[ht]\centering\small
\caption{From """ + n(NALL) + r""" programs to the benchmark.}
\label{tab:funnel}
\begin{tabular}{lr}
\toprule
 & Programs \\
\midrule
Pool (one program per CodeNet problem, one masked statement) & """ + n(NALL) + r""" \\
\quad masked region never executes (declared unreachable, confirmed by tracing 10,000 inputs) & $-$""" + n(dead) + r""" \\
\quad original program fails in the execution environment (\texttt{fractions.gcd} """ + str(gcd) + r""", missing module """ + str(mod) + r""", other """ + str(oth) + r""") & $-$""" + n(unrun) + r""" \\
\quad generator rejected after repair ($<80\%$ clean inputs) & $-$""" + n(lowclean) + r""" \\
\quad fewer than 200 covering inputs after 10,000 draws & $-$""" + str(len(lt200)) + r""" \\
\midrule
Benchmark: accepted generator, 200 inputs that execute the masked region & """ + n(N) + r""" \\
\bottomrule
\end{tabular}
\end{table}

\subsection{The benchmark}
Table~\ref{tab:comp} compares the benchmark with the pool. While-masks are under-represented in the benchmark (""" + str(CB["node_type"]["While"]) + r""" of """ + str(CA["node_type"]["While"]) + r""") because \texttt{while} loops are more often in unused helpers. Every benchmark problem has exactly 200 kept inputs, so all verdicts rest on the same number of executions.

\paragraph{Oracle tiers.} The oracle is the original program, not the official expected output. Among the """ + n(N) + r""" benchmark programs, """ + str(S.get("ok_match", 0)) + r""" reproduce the official sample output, """ + str(S.get("ok_mismatch", 0)) + r""" run on the sample but print something else, """ + str(S.get("error", 0)) + r""" raise an exception on the official sample although at least 80\% of the generated inputs run cleanly (the generator follows the input format the program actually reads), """ + str(S.get("timeout", 0)) + r""" exceed the time limit on the sample and """ + str(S.get("no_seed", 0)) + r""" have no sample. The task for every tier is well defined, reproduce the behaviour of the given program, and the tiers are recorded per problem so that results can be restricted to the first tier.

\begin{table}[ht]\centering\small
\caption{Composition of the pool and of the benchmark.}
\label{tab:comp}
\begin{tabular}{lrrr}
\toprule
 & Pool & Benchmark & Excluded \\
\midrule
Programs & """ + n(NALL) + " & " + n(N) + " & " + n(CE["n"]) + r""" \\
If / For / While & """ + "/".join(str(CA["node_type"][t]) for t in ["If", "For", "While"]) + " & " + "/".join(str(CB["node_type"][t]) for t in ["If", "For", "While"]) + " & " + "/".join(str(CE["node_type"][t]) for t in ["If", "For", "While"]) + r""" \\
Mask in first / middle / last third & """ + "/".join(str(CA["position"][t]) for t in ["first_third", "middle_third", "last_third"]) + " & " + "/".join(str(CB["position"][t]) for t in ["first_third", "middle_third", "last_third"]) + " & " + "/".join(str(CE["position"][t]) for t in ["first_third", "middle_third", "last_third"]) + r""" \\
Program length, lines (min / median / max) & """ + f"{CA['loc_min']} / {int(CA['loc_median'])} / {CA['loc_max']}" + " & " + f"{CB['loc_min']} / {int(CB['loc_median'])} / {CB['loc_max']}" + " & " + f"{CE['loc_min']} / {int(CE['loc_median'])} / {CE['loc_max']}" + r""" \\
Masked lines (median) & """ + f"{int(CA['mask_lines_median'])} & {int(CB['mask_lines_median'])} & {int(CE['mask_lines_median'])}" + r""" \\
Statement translated from Japanese & """ + f"{CA['statement_source'].get('translated:claude-opus-5-5', 0)} & {CB['statement_source'].get('translated:claude-opus-5-5', 0)} & {CE['statement_source'].get('translated:claude-opus-5-5', 0)}" + r""" \\
\bottomrule
\end{tabular}
\end{table}

\section{Method}
\label{sec:method}
\subsection{Input generator}
\label{sec:gen}
Claude Opus 5.5 (effort high) is given the English statement, the original program with the masked line range marked, and the CodeNet sample input, and writes a Python module containing a list of hand-picked edge-case inputs (\texttt{EXAMPLES}) and a function returning a Hypothesis strategy \cite{hypothesis} that generates one complete valid stdin text per draw. The prompt asks for inputs that execute the masked lines; if the region can never execute the model marks the module \texttt{MASK\_UNREACHABLE}. The module is validated by drawing 60 inputs (seed 42) and running the original under a line tracer: it is accepted when at least 80\% of the inputs run cleanly within the time limit and at least one reaches the masked lines (or the module is marked unreachable and none does); otherwise the validation failures are returned for one repair round. Over the pool, """ + str(T["strategy_rounds"].get("1", 0)) + r""" modules were accepted or rejected after one round and """ + str(T["strategy_rounds"].get("2", 0)) + r""" needed the repair round; for the benchmark problems the split is """ + str(I["strategy_rounds_bench"].get("1", 0)) + "/" + str(I["strategy_rounds_bench"].get("2", 0)) + r""". Generator writing cost \$""" + f"{T['strategy_cost']['first_pass_usd'] + T['strategy_cost']['rerun_usd']:.1f}" + r""" (""" + n(T["strategy_cost"]["tokens_in_first_pass"]) + r""" input and """ + n(T["strategy_cost"]["tokens_out_first_pass"]) + r""" output tokens in the first pass).

\subsection{Drawing and filtering}
Inputs are drawn in batches of 500 (Hypothesis seed = batch index) after the examples and the CodeNet sample. The original program is run on each input under the tracer; an input is kept when the program exits normally within 8~seconds, at least one masked line executes, the output is at most 64\,kB, and the input is not a duplicate. Drawing stops at 200 kept inputs or after 10,000 draws. The normalised output of the original (trailing whitespace stripped per line) is stored as the expected output. """ + str(I["batches_1"]) + r""" of the """ + n(N) + r""" benchmark problems reached 200 kept inputs within the first batch of 500 draws; the median number of draws is """ + str(int(I["drawn_median"])) + r""".

\subsection{Strength: mutation score}
The masked region is mutated with standard operators \cite{mutation}: comparison and arithmetic operator swaps, integer constants $\pm1$, boolean flips, \texttt{and}/\texttt{or} swaps, condition negation, \texttt{break}/\texttt{continue} swaps and deletion of simple statements, up to 30 compilable, distinct mutants per problem. Each mutant is run on the kept inputs in order until the first input whose output differs from the original or that raises or times out (counted as a kill). The mutation score is the fraction of mutants killed. Because mutants that are semantically equivalent in context cannot be killed, the score is a lower bound on the detection power of the input set. The index of the first killing input is recorded per mutant.

\subsection{Completion generation}
Each of the four models receives the same prompt per task and returns one completion. Qwen3-Coder-Next (Q8\_0) and GLM-4.5-Air (Q5\_K\_M) run on dedicated llama-server instances with prompt caching disabled (\texttt{--no-cache-prompt --cache-ram 0}); the client verifies for every request that no cached prompt tokens were used. Claude Sonnet 4.6 and GPT-5.4-mini are called through their vendor APIs. Generation settings are identical to the earlier runs of this project: temperature 0, seed 42, top-$k$ 1 and top-$p$ 1 where supported, 32,768-token context, 2,048 output tokens. All """ + n(NALL) + r""" pool tasks were generated for every model without errors; only the """ + n(N) + r""" benchmark tasks are judged. Wall-clock: Qwen 2.4~h, GLM 1.7~h, Claude 2.8~h, GPT 0.4~h, run in parallel.

\subsection{Judging}
Completions are extracted, spliced into the masked program and syntax-checked with the unified extractor (a fixed set of candidate indentation variants, deterministic tie-breaking). Each syntactically valid variant is run on all kept inputs with an 8-second limit. A timeout is re-run serially before it counts, and all problems with remaining timeouts were re-judged on the idle machine, because timeouts under parallel load proved unreliable. The best variant is the one agreeing with the original on most inputs; the completion is correct only if it agrees on all. The per-input agreement vector is stored, so the verdict after the first $k$ inputs can be reported for any $k$.

\subsection{Execution environment and determinism}
\label{sec:env}
Every program execution (validation, drawing, mutation, judging) uses one dedicated interpreter, Python 3.12.3 with numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx and sortedcontainers, with \texttt{PYTHONHASHSEED=0} and all numerical thread pools limited to one thread. A determinism audit re-generated 20 completions per local model on an otherwise idle server: """ + str(T["determinism"]["qwen"]["identical"]) + "/" + str(T["determinism"]["qwen"]["units"]) + r""" identical for Qwen and """ + str(T["determinism"]["glm"]["identical"]) + "/" + str(T["determinism"]["glm"]["units"]) + r""" for GLM. The API models expose no seed; their determinism rests on temperature~0.

\section{Input sets and their strength}
\label{sec:strength}
Table~\ref{tab:inputs} summarises the """ + n(N) + r""" input sets. The number of distinct expected outputs per set is the simplest indicator of how much behaviour the inputs exercise: the median is """ + str(int(I["distinct_outputs_median"])) + r""" distinct outputs among 200 inputs; """ + str(I["distinct_outputs_lt10"]) + r""" sets have fewer than 10 (problems with yes/no or small-integer answers).

\begin{table}[ht]\centering\small
\caption{The """ + n(N) + r""" input sets.}
\label{tab:inputs}
\begin{tabular}{lr}
\toprule
Kept inputs per problem & 200 (all """ + n(N) + r""" problems) \\
Draws per problem, median (max) & """ + f"{int(I['drawn_median'])} ({n(I['drawn_max'])})" + r""" \\
Kept inputs from hand-picked examples / CodeNet sample / Hypothesis draws & """ + f"{n(I['from_examples_total'])} / {I['from_codenet_total']} / {n(I['from_drawn_total'])}" + r""" \\
Hand-picked examples per problem, median & """ + str(int(I["example_median"])) + r""" \\
Share of clean runs that execute the mask, median & """ + p(I["mask_hit_rate_median"] * 1, 1) + r"""\% \\
Problems where fewer than half of the clean runs execute the mask & """ + str(I["mask_hit_rate_lt50"]) + r""" \\
Distinct expected outputs per set, median & """ + str(int(I["distinct_outputs_median"])) + r""" \\
\quad sets with 1 / 2--9 / 10--49 / 50--149 / 150--200 distinct outputs & """ + " / ".join(str(I["distinct_outputs_hist"].get(k, 0)) for k in ["1", "2-9", "10-49", "50-149", "150-200"]) + r""" \\
\bottomrule
\end{tabular}
\end{table}

Table~\ref{tab:mut} gives the mutation results. """ + n(M["mutants_total"]) + r""" mutants were evaluated (""" + str(M["mutants_30"]) + r""" problems reached the cap of 30; the masked regions of the others admit fewer distinct compilable mutants); """ + n(M["killed_total"]) + r""" were killed. The mean mutation score is """ + f"{M['score_mean']:.3f}" + r""" and the median """ + f"{M['score_median']:.2f}" + r"""; """ + str(M["score_1"]) + r""" input sets kill every mutant and """ + str(M["score_lt05"]) + r""" kill fewer than half. Kills happen early: """ + f"{M['killed_first5_share']:.1f}" + r"""\% of all kills occur within the first 5 kept inputs and """ + f"{M['killed_first50_share']:.1f}" + r"""\% within the first 50, but for """ + str(M["tasks_max_first_kill_ge50"]) + r""" problems at least one mutant is first killed by input 50 or later and for """ + str(M["tasks_max_first_kill_ge100"]) + r""" by input 100 or later. The surviving mutants are dominated by constant shifts ($\pm1$ on integer literals) and statement deletions, which are the operators most likely to produce equivalent mutants inside loops (for example changing a bound that the data never reaches, or deleting a redundant assignment).

\begin{table}[ht]\centering\small
\caption{Mutation testing of the masked regions (""" + n(N) + r""" problems).}
\label{tab:mut}
\begin{tabular}{lr}
\toprule
Mutants evaluated (total / median per problem / problems at the cap of 30) & """ + f"{n(M['mutants_total'])} / {int(M['mutants_median'])} / {M['mutants_30']}" + r""" \\
Mutants killed & """ + n(M["killed_total"]) + r""" \\
Mutation score: mean / median / quartiles & """ + f"{M['score_mean']:.3f} / {M['score_median']:.2f} / {M['score_q1']:.2f}--{M['score_q3']:.2f}" + r""" \\
\quad problems with score 1.0 / [0.9,1) / [0.75,0.9) / [0.5,0.75) / $<$0.5 & """ + " / ".join(str(M["score_hist"].get(k, 0)) for k in ["1.0", "[0.9,1)", "[0.75,0.9)", "[0.5,0.75)", "<0.5"]) + r""" \\
\quad mean score for If / For / While masks & """ + " / ".join(f"{M['score_by_node_type'][t]:.3f}" for t in ["If", "For", "While"]) + r""" \\
Kills within the first 5 / 20 / 50 inputs (share of all kills) & """ + f"{M['killed_first5_share']:.1f}\\% / {M['killed_first20_share']:.1f}\\% / {M['killed_first50_share']:.1f}\\%" + r""" \\
Problems whose latest first-kill is at input $\geq 50$ / $\geq 100$ & """ + f"{M['tasks_max_first_kill_ge50']} / {M['tasks_max_first_kill_ge100']}" + r""" \\
Most frequent survivors & """ + "; ".join(f"{k.replace('->', r'$\\to$').replace('_', r'\_')} {v}" for k, v in list(M["survivors_by_operator"].items())[:5]) + r""" \\
\bottomrule
\end{tabular}
\end{table}

\section{Results}
\label{sec:results}
Table~\ref{tab:acc} reports the number of benchmark problems on which each model's completion agrees with the original on every kept input, overall and by mask type, mask position and program length tercile. """ + J[best]["name"] + r""" is correct on """ + f"{J[best]['correct']}" + r""" problems (""" + f"{J[best]['acc']}" + r"""\%); the other three lie between """ + f"{J[FAMS[-1]]['acc']}" + r"""\% and """ + f"{J[FAMS[1]]['acc']}" + r"""\%. Masks in the middle third of the program are the hardest for every model.

\begin{table}[ht]\centering\small
\caption{Completions that agree with the original program on all kept inputs (""" + n(N) + r""" problems). Program-length terciles split at """ + f"{J[best]['loc_terciles'][0]} and {J[best]['loc_terciles'][1]}" + r""" lines.}
\label{tab:acc}
\begin{tabular}{lrrrrrrrrrrr}
\toprule
Model & Correct & \% & If & For & While & First & Middle & Last & Short & Medium & Long \\
 & /""" + n(N) + r""" & & /""" + str(CB["node_type"]["If"]) + r""" & /""" + str(CB["node_type"]["For"]) + r""" & /""" + str(CB["node_type"]["While"]) + r""" & /""" + str(CB["position"]["first_third"]) + r""" & /""" + str(CB["position"]["middle_third"]) + r""" & /""" + str(CB["position"]["last_third"]) + r""" & /""" + str(J[best]["by_loc"]["short"][1]) + r""" & /""" + str(J[best]["by_loc"]["medium"][1]) + r""" & /""" + str(J[best]["by_loc"]["long"][1]) + r""" \\
\midrule""")
for f in FAMS:
    j = J[f]; b = j["by_node_type"]; q = j["by_position"]; l = j["by_loc"]
    A(f"{j['name']} & {j['correct']} & {j['acc']} & {b['If'][0]} & {b['For'][0]} & {b['While'][0]} & {q['first_third'][0]} & {q['middle_third'][0]} & {q['last_third'][0]} & {l['short'][0]} & {l['medium'][0]} & {l['long'][0]} \\\\")
A(r"""\bottomrule
\end{tabular}
\end{table}

\paragraph{How completions fail.} Table~\ref{tab:fail} classifies the incorrect completions by the first disagreeing input: the completed program printed a different output, raised an exception, exceeded 8~seconds, or had no syntactically valid variant. Most failures are wrong outputs, not crashes. The distribution of the agreement count among incorrect completions shows that many wrong completions agree with the original on a majority of inputs: a completion that passes 100 to 198 of 200 inputs would be accepted by a small test set, and """ + "/".join(str(J[f]["wrong_agree_hist"].get("199", 0)) for f in FAMS) + r""" completions (""" + "/".join(J[f]["name"] for f in FAMS) + r""") fail on exactly one input.

\begin{table}[ht]\centering\small
\caption{Incorrect completions by first disagreement and by number of agreeing inputs.}
\label{tab:fail}
\begin{tabular}{lrrrrrrrrrr}
\toprule
 & \multicolumn{4}{c}{First disagreement} & & \multicolumn{5}{c}{Agreeing inputs (of 200)} \\
\cmidrule{2-5}\cmidrule{7-11}
Model & Output & Exception & Timeout & Syntax & Wrong & 0 & 1--99 & 100--189 & 190--198 & 199 \\
\midrule""")
for f in FAMS:
    j = J[f]; w = j["wrong_reason"]; h = j["wrong_agree_hist"]
    A(f"{j['name']} & {w.get('output mismatch', 0)} & {w.get('runtime error', 0)} & {w.get('timeout', 0)} & {w.get('syntax error (no runnable variant)', 0)} & {j['judged'] - j['correct']} & {h.get('0', 0)} & {h.get('1-99', 0)} & {h.get('100-189', 0)} & {h.get('190-198', 0)} & {h.get('199', 0)} \\\\")
A(r"""\bottomrule
\end{tabular}
\end{table}

\paragraph{How many inputs are needed.} Table~\ref{tab:sat} counts the completions judged correct when only the first $k$ kept inputs are used. The first five inputs accept """ + "/".join(str(J[f]["verdict_at_k"]["5"]) for f in FAMS) + r""" completions that all 200 inputs do not; from $k=50$ to $k=200$ the count still changes by """ + "/".join(str(J[f]["verdict_at_k"]["50"] - J[f]["verdict_at_k"]["200"]) for f in FAMS) + r""" (""" + "/".join(J[f]["name"] for f in FAMS) + r"""). Agreement with the original program on 50 inputs is therefore not yet a stable verdict, though the correction beyond 100 inputs is small.

\begin{table}[ht]\centering\small
\caption{Completions judged correct using only the first $k$ inputs.}
\label{tab:sat}
\begin{tabular}{lrrrrrr}
\toprule
$k$ & 5 & 10 & 20 & 50 & 100 & 200 \\
\midrule""")
for f in FAMS: A(f"{J[f]['name']} & " + " & ".join(str(J[f]["verdict_at_k"][k]) for k in KS) + r" \\")
A(r"""\bottomrule
\end{tabular}
\end{table}

\paragraph{Agreement between models.} """ + str(X["all_four"]) + r""" problems are solved by all four models, """ + str(X["none"]) + r""" by none, and """ + str(X["union"]) + r""" by at least one (Table~\ref{tab:cross}). """ + J[best]["name"] + r""" is the only correct model on """ + str(X["only_model"][best]) + r""" problems. The problems nobody solves are over-represented among For and If masks (""" + ", ".join(f"{t} {X['none_by_node_type'].get(t, 0)}" for t in ["If", "For", "While"]) + r""").

\begin{table}[ht]\centering\small
\caption{Cross-model agreement on the """ + n(N) + r""" problems.}
\label{tab:cross}
\begin{tabular}{lr}
\toprule
Problems solved by 0 / 1 / 2 / 3 / 4 models & """ + " / ".join(str(X["n_models_correct_hist"].get(str(k), 0)) for k in range(5)) + r""" \\
Solved by all four / by at least one & """ + f"{X['all_four']} / {X['union']}" + r""" \\
Solved by exactly one model (""" + ", ".join(J[f]["name"] for f in FAMS) + r""") & """ + " / ".join(str(X["only_model"][f]) for f in FAMS) + r""" \\
Solved by both models of a pair: """ + "; ".join(f"{J[a]['name'].split()[0]}--{J[b]['name'].split()[0]} {X['pairwise_both_correct'].get(f'{a}&{b}', X['pairwise_both_correct'].get(f'{b}&{a}'))}" for i, a in enumerate(FAMS) for b in FAMS[i + 1:]) + r""" & \\
\bottomrule
\end{tabular}
\end{table}

\paragraph{Accuracy and test strength.} Table~\ref{tab:accmut} splits accuracy by the mutation score of the input set and by the number of distinct expected outputs. Problems whose input sets kill every mutant are not systematically easier or harder for the models, which indicates that the verdicts are not driven by weak input sets; problems with very few distinct outputs (1--9) have a higher fraction of accepted completions, as expected when the output space is small.

\begin{table}[ht]\centering\small
\caption{Correct completions by mutation score of the input set and by distinct expected outputs (correct/problems).}
\label{tab:accmut}
\begin{tabular}{lrrrrr|rrrrr}
\toprule
 & \multicolumn{5}{c}{Mutation score} & \multicolumn{5}{c}{Distinct outputs} \\
Model & 1.0 & [0.9,1) & [0.75,0.9) & [0.5,0.75) & $<$0.5 & 1 & 2--9 & 10--49 & 50--149 & 150--200 \\
\midrule""")
for f in FAMS:
    j = J[f]; a = j["acc_by_mutation_bin"]; d = j["acc_by_distinct_outputs"]
    A(f"{j['name']} & " + " & ".join(frac(a[k]) for k in ["1.0", "[0.9,1)", "[0.75,0.9)", "[0.5,0.75)", "<0.5"]) + " & " + " & ".join(frac(d[k]) for k in ["1", "2-9", "10-49", "50-149", "150-200"]) + r" \\")
A(r"""\bottomrule
\end{tabular}
\end{table}

\paragraph{Timeouts.} After the serial re-check and the idle re-run, """ + "/".join(str(J[f]["timeouts_final_gt0"]) for f in FAMS) + r""" problems per model (""" + "/".join(J[f]["name"] for f in FAMS) + r""") still have at least one input on which the completed program exceeds 8~seconds; none of these completions is otherwise correct on all inputs, and only one problem times out for all four models, so the remaining timeouts are properties of the completions (typically a loop bound or data structure that makes the completion asymptotically slower than the original), not of the inputs.

\section{Observations}
\begin{itemize}
\item \textbf{Half of the pool cannot be checked by behaviour.} """ + n(dead) + r""" of """ + n(NALL) + r""" masked regions (""" + p(dead, NALL) + r"""\%) never execute on any input. Any test-based evaluation that does not trace coverage of the masked region accepts arbitrary completions for these tasks. Reporting correctness only on the """ + n(N) + r""" problems whose masks are provably exercised removes this source of inflated scores.
\item \textbf{Behavioural correctness is low for all four models.} The best model is correct on about half of the problems and the others on about a quarter to a third. Because each input set has a measured, mostly high mutation score, these numbers reflect behavioural errors in the completions rather than weak tests.
\item \textbf{Many wrong completions are almost right.} A large share of the incorrect completions agree with the original on more than half of the inputs. Small hand-written test sets would accept a considerable fraction of them; 200 covering inputs do not.
\item \textbf{The verdict saturates slowly.} The number of accepted completions keeps decreasing up to 100--200 inputs for every model, and the mutation analysis shows a minority of problems whose mutants are only killed by late inputs. Fifty inputs are not enough; 200 is a reasonable operating point for this benchmark.
\item \textbf{Mutation scores are lower bounds.} Surviving mutants are dominated by $\pm1$ constant shifts and statement deletions inside loops, operator classes with a high rate of equivalent mutants; the true detection power of the input sets is higher than the reported score.
\end{itemize}

\section{Cost and compute}
Generator writing: about \$""" + f"{T['strategy_cost']['first_pass_usd'] + T['strategy_cost']['rerun_usd']:.1f}" + r""" of Claude Opus 5.5 usage for """ + n(NALL) + r""" programs (36~minutes of wall-clock for the first pass on 8 parallel workers, plus a 44-program rerun). Statement translation: \$1.94. Input drawing: """ + f"{I['seconds_total'] / 3600:.1f}" + r""" CPU-hours of program execution for the benchmark problems (the excluded dead-region programs cost more, 10,000 traced draws each). Mutation scoring: """ + f"{M['seconds_total'] / 3600:.1f}" + r""" CPU-hours. Completion generation: 0.4--2.8~hours per model in parallel. Judging: 3~h~49~min wall-clock for the four models on 8 parallel processes, plus the idle re-run of the problems with timeouts.

\section{Limitations}
\begin{itemize}
\item The oracle is the original program. """ + str(S.get("ok_mismatch", 0)) + r""" benchmark programs do not reproduce the official sample output and """ + str(S.get("error", 0)) + r""" fail on the official sample input; completions are judged against the program's behaviour, which is the task posed to the model, but these tiers are recorded and results can be restricted to the """ + str(S.get("ok_match", 0)) + r""" programs that match the official output.
\item Generated inputs are moderate in size (lists of at most a few hundred elements) so that 200 executions per variant stay cheap; a completion that is only wrong or slow on maximum-size inputs is accepted.
\item """ + str(len(lt200)) + r""" problems whose masked region is reached only by rare inputs (fewer than 200 covering inputs in 10,000 draws) are excluded; a benchmark that admits variable input-set sizes could include them.
\item Equivalent mutants make the mutation score a lower bound, and the operator set covers only the masked statement.
\item The """ + n(unrun) + r""" programs that fail in Python 3.12 (mostly \texttt{fractions.gcd}) are excluded although """ + str(gcd) + r""" of them could be recovered with a compatibility shim.
\end{itemize}

\appendix
\section{Files}
All artefacts are under \texttt{benchmark\_1212\_v1/} on the project server: \texttt{manifest.jsonl} (pool metadata), \texttt{tasks/} (original, masked, ground truth, statement per task), \texttt{strategies/<pid>/} (generator module, validation record), \texttt{inputs/<pid>/} (kept inputs with expected outputs, summary), \texttt{mutation/<pid>/} (mutants and kill records), \texttt{generation/<fam>/} (raw completions), \texttt{judge/<fam>/<task>/result.json} (per-task verdict, agreement vector, verdict at $k$), \texttt{results/judge\_<fam>.jsonl} (rebuilt from the per-task files), \texttt{results/final588\_tables.json} (every number in this document), \texttt{audits/} (determinism), \texttt{logs/seed\_check\_all\_venvprog.json} (oracle tiers).

\begin{thebibliography}{9}
\bibitem{evalplus} J.~Liu, C.~S. Xia, Y.~Wang, L.~Zhang. Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation. NeurIPS 2023.
\bibitem{alphacode} Y.~Li et al. Competition-level code generation with AlphaCode. Science 378(6624), 2022.
\bibitem{hypothesis} D.~R. MacIver, Z.~Hatfield-Dodds et al. Hypothesis: A new approach to property-based testing. Journal of Open Source Software 4(43), 2019.
\bibitem{mutation} M.~Papadakis, M.~Kintis, J.~Zhang, Y.~Jia, Y.~Le Traon, M.~Harman. Mutation Testing Advances: An Analysis and Survey. Advances in Computers 112, 2019.
\bibitem{difftest} W.~M. McKeeman. Differential Testing for Software. Digital Technical Journal 10(1), 1998.
\end{thebibliography}
\end{document}""")
(ROOT / "paper" / "main.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
print("wrote", ROOT / "paper" / "main.tex", len(L), "chunks")
