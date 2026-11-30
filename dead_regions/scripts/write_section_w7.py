#!/usr/bin/env python3
"""W7: write files/section_dead_regions.tex and its tables from w7_dead_regions/server/results/.
Tables: tab_dead526_causes.tex (cause x statement type), tab_dead526_sets.tex (588 vs 526 characteristics incl. dead-code
prevalence), tab_dead526_proxy.tex (AST-exact proxy per model)."""
import csv, json, collections
from pathlib import Path

ROOT = Path("/Users/<user>/Downloads/DrZane_Paper_A")
RES = ROOT / "w7_dead_regions" / "server" / "results"
FILES = ROOT / "files"
FAMS = [("claude", "Claude Sonnet 4.6"), ("qwen", "Qwen3-Coder-Next"), ("gpt", "GPT-5.4-mini"), ("glm", "GLM-4.5-Air")]
NT = ["If", "For", "While"]

rows = list(csv.DictReader((RES / "dead_regions.csv").open()))
ref = {r["problem_id"]: r for r in csv.DictReader((RES / "refinements.csv").open())}
refs = json.load((RES / "refinements.json").open())
summ = json.load((RES / "dead_regions_summary.json").open())
sets = json.load((RES / "set_comparison.json").open())
proxy = json.load((RES / "ast_exact_summary.json").open())
prev = json.load((RES / "dead_code_prevalence.json").open())
N = len(rows)
assert N == 526 and summ["mask_hit_any"] == 0 and len(ref) == 526


def tex(s):
    return s.replace("_", "\\_").replace("%", "\\%").replace("&", "\\&").replace("#", "\\#")


def category(r):
    c, s = r["cause"], r["sub"]
    rf = ref[r["problem_id"]]
    if rf["numba_decorated"] == "True":
        return "E", "Region inside a numba-compiled function", "executes, but compiled code is invisible to the line tracer"
    if c in ("function never called", "method never called"):
        kind = "method" if c.startswith("method") else "function"
        if rf["shadowed"] == "True":
            return "A", "Never-called function or method", "first of two definitions with the same name (shadowed)"
        if s.startswith("never referenced"):
            return "A", "Never-called function or method", f"{kind} never referenced in the file"
        if s.startswith("referenced only"):
            return "A", "Never-called function or method", f"{kind} referenced only from other dead code"
        return "A", "Never-called function or method", f"{kind} referenced on an executed line, never called"
    if c in ("code after an unconditional exit()", "code after an unconditional return/raise/break/continue"):
        return "B", "Code after an unconditional exit", "after \\texttt{exit()}" if "exit" in c else f"after {s}"
    if c == "code after a statement that never completes normally":
        return "B", "Code after an unconditional exit", "after a statement that always returns, exits or raises"
    if c.startswith("if-branch") or c.startswith("else-branch"):
        which = "if-branch" if c.startswith("if-branch") else "else-branch"
        if s == "constant condition":
            return "C", "Branch never taken", f"{which}, constant condition (input-independent)"
        return "C", "Branch never taken", f"{which}, input-dependent condition never satisfied"
    if c.startswith("loop"):
        return "D", "Loop body never entered", s
    return "F", "Other", f"{c}: {s}"[:80]


cat = collections.OrderedDict()
for r in rows:
    code, name, sub = category(r)
    d = cat.setdefault(code, {"name": name, "subs": collections.OrderedDict(), "n": collections.Counter()})
    d["n"][r["node_type"]] += 1
    d["subs"].setdefault(sub, collections.Counter())[r["node_type"]] += 1
cat = collections.OrderedDict(sorted(cat.items()))
for d in cat.values():
    d['subs'] = collections.OrderedDict(sorted(d['subs'].items(), key=lambda kv: -sum(kv[1].values())))

# ------------------------------------------------------------------ table 1: causes
L = ["\\begin{table}[htbp]", "\\centering", "\\scriptsize", "\\setlength{\\tabcolsep}{2.5pt}",
     "\\caption{Why the 526 excluded masked regions never execute. The cause is the first block enclosing the masked statement "
     "that is never entered when the original program runs on the CodeNet sample input, the generator's example inputs and 25 "
     "drawn inputs; when every enclosing block is entered, the statement preceding the mask in its block is the cause. "
     "Counts by the type of the masked statement.}",
     "\\label{tab:dead526-causes}", "\\begin{tabular}{llrrrr}", "\\toprule",
     "Cause & Detail & If & For & While & Total \\\\", "\\midrule"]
for code, d in cat.items():
    tot = sum(d["n"].values())
    L.append(f"\\textbf{{{tex(d['name'])}}} & & \\textbf{{{d['n']['If']}}} & \\textbf{{{d['n']['For']}}} & \\textbf{{{d['n']['While']}}} & \\textbf{{{tot}}} \\\\")
    for sub, c in d["subs"].items():
        L.append(f" & {sub if sub.startswith('after') else tex(sub)} & {c['If']} & {c['For']} & {c['While']} & {sum(c.values())} \\\\")
L += ["\\midrule", f"All & & {sum(1 for r in rows if r['node_type']=='If')} & {sum(1 for r in rows if r['node_type']=='For')} & "
      f"{sum(1 for r in rows if r['node_type']=='While')} & {N} \\\\", "\\bottomrule", "\\end{tabular}", "\\end{table}"]
(FILES / "tab_dead526_causes.tex").write_text("\n".join(L) + "\n")

# ------------------------------------------------------------------ table 2: sets
b, dd = sets["bench588"], sets["dead526"]
pb, pd_ = prev["bench588"], prev["dead526"]
def pc(c, n): return f"{c} ({100*c/n:.0f}\\%)"
L = ["\\begin{table}[htbp]", "\\centering", "\\small",
     "\\caption{The 588 benchmark problems and the 526 programs excluded for a dead masked region: mask and program characteristics "
     "(construction manifest) and dead code in the program itself (line coverage on the same inputs as Table~\\ref{tab:dead526-causes}). "
     "A function is dead when no statement of its body executes. Percentages are within each column.}", "\\label{tab:dead526-sets}",
     "\\begin{tabular}{lrr}", "\\toprule", " & Benchmark (588) & Dead region (526) \\\\", "\\midrule",
     "\\multicolumn{3}{l}{\\emph{Masked statement}} \\\\"]
for t in NT:
    L.append(f"\\quad {t} & {pc(b['node_type'].get(t,0),588)} & {pc(dd['node_type'].get(t,0),526)} \\\\")
L.append("\\multicolumn{3}{l}{\\emph{Position of the mask in the file}} \\\\")
for k, lab in (("first_third", "first third"), ("middle_third", "middle third"), ("last_third", "last third")):
    L.append(f"\\quad {lab} & {pc(b['mask_position_bin'].get(k,0),588)} & {pc(dd['mask_position_bin'].get(k,0),526)} \\\\")
L.append("\\multicolumn{3}{l}{\\emph{Statement enclosing the mask}} \\\\")
for k, lab in (("FunctionDef", "function body"), ("For", "for loop"), ("While", "while loop"), ("If", "if branch"), ("Module", "module level"), ("Try", "try")):
    L.append(f"\\quad {lab} & {pc(b['parent_node_type'].get(k,0),588)} & {pc(dd['parent_node_type'].get(k,0),526)} \\\\")
L.append("\\multicolumn{3}{l}{\\emph{Size}} \\\\")
L.append(f"\\quad masked lines, median (IQR) & {b['mask_line_count']['median']:.0f} ({b['mask_line_count']['p25']}--{b['mask_line_count']['p75']}) & "
         f"{dd['mask_line_count']['median']:.0f} ({dd['mask_line_count']['p25']}--{dd['mask_line_count']['p75']}) \\\\")
L.append(f"\\quad program lines, median (IQR) & {b['total_source_loc']['median']:.0f} ({b['total_source_loc']['p25']}--{b['total_source_loc']['p75']}) & "
         f"{dd['total_source_loc']['median']:.0f} ({dd['total_source_loc']['p25']}--{dd['total_source_loc']['p75']}) \\\\")
L.append("\\multicolumn{3}{l}{\\emph{Original program}} \\\\")
L.append(f"\\quad reproduces the CodeNet sample output & {pc(b['seed_check'].get('ok_match',0),588)} & {pc(dd['seed_check'].get('ok_match',0),526)} \\\\")
L.append(f"\\quad functions defined, median & {pb['funcs_median']:.0f} & {pd_['funcs_median']:.0f} \\\\")
L.append(f"\\quad has at least one dead function & {pc(pb['with_dead_function'],588)} & {pc(pd_['with_dead_function'],526)} \\\\")
L.append(f"\\quad has three or more dead functions & {pc(pb['with_ge3_dead_functions'],588)} & {pc(pd_['with_ge3_dead_functions'],526)} \\\\")
L.append(f"\\quad statement lines never executed, median (IQR) & {100*pb['dead_fraction_median']:.0f}\\% ({100*pb['dead_fraction_q1']:.0f}--{100*pb['dead_fraction_q3']:.0f}) & "
         f"{100*pd_['dead_fraction_median']:.0f}\\% ({100*pd_['dead_fraction_q1']:.0f}--{100*pd_['dead_fraction_q3']:.0f}) \\\\")
L += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
(FILES / "tab_dead526_sets.tex").write_text("\n".join(L) + "\n")

# ------------------------------------------------------------------ table 3: proxy
L = ["\\begin{table}[htbp]", "\\centering", "\\small",
     "\\caption{Syntactic-equivalence proxy on the stored completions of all 1,212 pool programs: a completion is AST-exact when, "
     "spliced into the program exactly as in the evaluation, it yields the same abstract syntax tree as the original "
     "(comments and formatting ignored). On the 588 benchmark problems every AST-exact completion is also behaviourally correct.}",
     "\\label{tab:dead526-proxy}", "\\begin{tabular}{lrrrr}", "\\toprule",
     "Model & Correct (588) & AST-exact (588) & AST-exact (526 dead) & AST-exact (98 other) \\\\", "\\midrule"]
for f, name in FAMS:
    p = proxy[f]
    L.append(f"{name} & {p['bench588']['correct']} ({100*p['bench588']['correct']/588:.1f}\\%) & {p['bench588']['ast_exact']} ({p['bench588']['ast_exact_pct']:.1f}\\%) & "
             f"{p['dead526']['ast_exact']} ({p['dead526']['ast_exact_pct']:.1f}\\%) & {p['other']['ast_exact']} ({p['other']['ast_exact_pct']:.1f}\\%) \\\\")
    assert p["bench588"]["exact_and_wrong"] == 0
L += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
(FILES / "tab_dead526_proxy.tex").write_text("\n".join(L) + "\n")

# ------------------------------------------------------------------ numbers for the text
def n_of(code): return sum(cat[code]["n"].values()) if code in cat else 0
def sub_of(code, prefix): return sum(sum(c.values()) for s, c in cat[code]["subs"].items() if s.startswith(prefix) or prefix in s) if code in cat else 0
nA, nB, nC, nD, nE, nF = (n_of(k) for k in "ABCDEF")
nA_never = sub_of("A", "never referenced"); nA_dead = sub_of("A", "referenced only"); nA_exec = sub_of("A", "referenced on an executed"); nA_shadow = sub_of("A", "shadowed")
nA_method = sum(1 for r in rows if category(r)[0] == "A" and r["cause"].startswith("method"))
nC_const = sub_of("C", "constant"); nC_input = nC - nC_const
n_inputs = summ["inputs_per_program"]
copies2, copies5, distinct = refs["template_copies_ge2"], refs["template_copies_ge5"], refs["distinct_dead_func_asts"]
dead_funcs_total = refs["dead_funcs"]
top = [(k, v) for k, v in refs["owner_counts"] if v >= 14]
top_txt = ", ".join(f"\\texttt{{{tex(k)}}} ({v})" for k, v in top)
letter_names = sum(v for k, v in refs["owner_counts"] if len(k) == 1 or k.startswith("exam"))
crash = refs["gen_says_crash"]
in_func = dd["parent_node_type"].get("FunctionDef", 0); in_func_b = b["parent_node_type"].get("FunctionDef", 0)
while_dead = dd["node_type"].get("While", 0); while_b = b["node_type"].get("While", 0)
early_dead = dd["mask_position_bin"].get("first_third", 0) + dd["mask_position_bin"].get("middle_third", 0)
early_b = b["mask_position_bin"].get("first_third", 0) + b["mask_position_bin"].get("middle_third", 0)
lo_b = min(proxy[f]["bench588"]["ast_exact_pct"] for f, _ in FAMS); hi_b = max(proxy[f]["bench588"]["ast_exact_pct"] for f, _ in FAMS)
lo_d = min(proxy[f]["dead526"]["ast_exact_pct"] for f, _ in FAMS); hi_d = max(proxy[f]["dead526"]["ast_exact_pct"] for f, _ in FAMS)
lo_c = 100 * min(proxy[f]["bench588"]["correct"] for f, _ in FAMS) / 588; hi_c = 100 * max(proxy[f]["bench588"]["correct"] for f, _ in FAMS) / 588
json.dump({"nA": nA, "nA_never": nA_never, "nA_dead": nA_dead, "nA_exec": nA_exec, "nA_shadow": nA_shadow, "nA_method": nA_method, "nB": nB, "nC": nC,
           "nC_const": nC_const, "nD": nD, "nE": nE, "nF": nF, "copies2": copies2, "copies5": copies5, "distinct": distinct, "top": top,
           "letter_names": letter_names, "crash": crash, "prev": prev}, (ROOT / "w7_dead_regions" / "analysis" / "text_numbers.json").open("w"), indent=1)

S = rf"""\section{{Why 526 masked regions never execute}}
\label{{sec:dead526}}

The construction funnel of Section~\ref{{sec:data}} removes 526 of the 1,212 pool programs because their masked region never
executes: the input generator declared the region unreachable and none of 10,000 drawn and traced inputs executed it. This is the
largest single step of the funnel, and this section characterises what it removes. For every excluded program we run the original
on the CodeNet sample input, on the generator's hand-written example inputs and on 25 further drawn inputs (seed 42;
{n_inputs['mean']:.0f} distinct inputs per program on average), record every executed line, and walk the chain of statements that
enclose the masked statement from the module level inwards. The first enclosing block that is never entered names the cause: a
function or method whose body never runs, an \texttt{{if}} branch that is never taken, a loop body that is never entered. When every
enclosing block is entered, the statement before the mask in the same block is the cause (an unconditional \texttt{{exit()}} or
\texttt{{return}}, or a compound statement that always leaves). Never-called functions are further split by how they are referenced,
and conditions into constant (a literal, or a name bound only to a literal at module level) and input-dependent ones. Functions
decorated with a \texttt{{numba}} just-in-time compiler are reported separately, because compiled code does not produce line events.
On none of the 526 programs did any of these inputs execute the mask; the generator's own written explanation of why it declared
the region unreachable (stored with each generator) names the same cause in the roughly one hundred cases we read.
Table~\ref{{tab:dead526-causes}} gives the result.

\input{{tab_dead526_causes}}

\paragraph{{Causes.}}
{nA} of the 526 regions ({100*nA/526:.0f}\%) lie inside a function or method that is never called. {nA_never} of these functions are
defined but never referenced anywhere in the file, {nA_dead} are referenced only from other code that itself never executes
(a helper of a helper), {nA_shadow} are the first of two definitions with the same name and are shadowed by the second, and
{nA_exec} are referenced on an executed line without being called (a lambda or a default argument that wraps them).
{nA_method} are methods of a class that is never instantiated or whose other members are the only ones used. The named functions
show what this dead code is: {top_txt} account for {sum(v for _, v in top)} of the {nA} cases. These are the reusable
personal libraries of a few prolific authors, pasted into every submission, of which the problem at hand exercises a handful of
members: {copies2} of the {dead_funcs_total} dead functions are AST-identical copies of a function that occurs in at least one other
excluded program, {copies5} occur in five or more, and the {dead_funcs_total} dead functions reduce to {distinct} distinct function bodies. A
second group are files that hold the author's solutions to several problems of one contest as functions \texttt{{A}}, \texttt{{B}},
\texttt{{C}}, \ldots\ or \texttt{{examA}}, \texttt{{examB}}, \ldots\ of which \texttt{{main}} calls one ({letter_names} cases); the
masked region sits in a solution to a different problem. The remaining {526 - nA} regions are rare patterns: {nB} follow an
unconditional exit in their block (\texttt{{exit()}} at module level, or a preceding statement that always returns or raises), {nC} sit
in a branch that is never taken ({nC_const} under a constant condition, {nC_input} under an input-dependent condition that no valid input
satisfies, such as a modulus parameter that the program always passes as 2), and {nD} are loop bodies that never execute. Finally,
{nE} regions are inside functions compiled by \texttt{{numba}}: rerunning them with the compiler disabled executes the mask on the
first inputs, so these {nE} regions are live code that the line tracer cannot observe, a limitation of the tracing-based filter rather
than dead code. In {crash} programs the generator notes that the reference program crashes or reads another problem's format on valid
inputs; the mask there lies in code behind the failure. Only the {nB + nC} regions of the second and third groups depend on a
condition at all, and none of them is a guard on the problem's constraints that a valid input could trigger: the branch taken only
when \texttt{{input()}} returns an empty line, the modulus the program always passes as 2, the debug flag bound to \texttt{{False}}.
Early returns on the valid-input path and constraint guards, the two mechanisms one might expect behind a 43\% exclusion rate, do
not occur.

\paragraph{{What the exclusion removes.}}
Table~\ref{{tab:dead526-sets}} compares the excluded programs with the 588 benchmark problems. The programs themselves are alike:
the same length (median {dd['total_source_loc']['median']:.0f} against {b['total_source_loc']['median']:.0f} lines), the same mask size
(median {dd['mask_line_count']['median']:.0f} against {b['mask_line_count']['median']:.0f} lines), and dead code is common in both groups.
{pb['with_dead_function']} of the 588 benchmark programs ({100*pb['with_dead_function']/588:.0f}\%) contain at least one function that never runs on
the same inputs, {pb['with_ge3_dead_functions']} ({100*pb['with_ge3_dead_functions']/588:.0f}\%) contain three or more, and the median benchmark program leaves
{100*pb['dead_fraction_median']:.0f}\% of its statement lines unexecuted, against {100*pd_['dead_fraction_median']:.0f}\% for the excluded programs. The
exclusion therefore does not remove a kind of program; it removes the programs in which the one masked statement chosen by the
construction (Section~\ref{{sec:data}}) happened to fall into the dead part. Because the dead part is almost always a helper library
defined above the code that runs, the excluded masks differ from the kept ones in where they sit: {100*in_func/526:.0f}\% are enclosed in a
function body against {100*in_func_b/588:.0f}\% of the benchmark masks, {100*early_dead/526:.0f}\% lie in the first two thirds of the file against
{100*early_b/588:.0f}\%, and \texttt{{while}} statements are over-represented ({100*while_dead/526:.0f}\% against {100*while_b/588:.0f}\%), the loops of generic
graph and number-theory helpers being \texttt{{while}} loops more often than the input-reading \texttt{{for}} loops of a main routine. The
benchmark consequently contains fewer masks inside helper functions and \texttt{{while}} loops than the raw pool, and the accuracies by
statement type in Section~\ref{{sec:results}} should be read with this shift in mind.

\input{{tab_dead526_sets}}

\paragraph{{Are the excluded regions easier or harder to complete?}}
Behavioural correctness cannot be measured on a region that never executes, which is why the regions are excluded. The completions
were nevertheless generated for all 1,212 programs with the same prompts, so a syntactic proxy is available: Table~\ref{{tab:dead526-proxy}}
counts the completions that reproduce the original's abstract syntax tree exactly. The proxy is conservative, since the models usually
write a semantically equivalent variant rather than the original's exact statements: on the benchmark it marks {lo_b:.1f}--{hi_b:.1f}\% of the
problems against {lo_c:.1f}--{hi_c:.1f}\% behaviourally correct, and every AST-exact completion is correct. On the excluded regions it is
lower for all four models ({lo_d:.1f}--{hi_d:.1f}\%). The dead regions are therefore not an easy subset whose removal lowers the reported
accuracies, and the proxy is too weak to call them harder. A region inside an unused library helper is also completed without
the cues a live region offers, the calling code and the data it is applied to, so the lower proxy is expected.

\input{{tab_dead526_proxy}}

\paragraph{{Files.}}
\texttt{{w7\_dead\_regions\_v1/results/}}: \texttt{{dead\_regions.csv}} (one row per excluded program: cause, sub-cause, enclosing chain,
coverage counts, dead fraction, the generator's explanation), \texttt{{refinements.csv}} (numba, shadowing, template copies),
\texttt{{dead\_code\_prevalence.csv}} (dead functions in the 588 and the 526), \texttt{{set\_comparison.json}},
\texttt{{ast\_exact\_<model>.csv}}; scripts \texttt{{classify\_dead\_regions.py}}, \texttt{{run\_cov.py}}, \texttt{{draw\_inputs.py}},
\texttt{{refine.py}}, \texttt{{dead\_code\_prevalence.py}}, \texttt{{ast\_exact\_proxy.py}}, \texttt{{compare\_sets.py}}.
"""
(FILES / "section_dead_regions.tex").write_text(S)
print("written; categories:", {k: (v["name"], sum(v["n"].values())) for k, v in cat.items()})
for k, v in cat.items():
    for s, c in v["subs"].items():
        print(f"  {k} {s}: {dict(c)}")
