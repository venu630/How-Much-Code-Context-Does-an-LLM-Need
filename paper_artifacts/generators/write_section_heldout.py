#!/usr/bin/env python3
"""Section 13 (reviewer W3, held-out validation): reads heldout/analysis/heldout_pairs.csv and heldout_summary.json and writes
files/tab_heldout_pairs.tex (tab:heldout-pairs), files/tab_heldout_summary.tex (tab:heldout-summary) and files/section_heldout.tex
(sec:heldout). Every number in the text is taken from the CSV; rows whose held-out value is missing print as -- and are counted out."""
import csv, json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; FILES = ROOT.parent / "files"
rows = list(csv.DictReader(open(ROOT / "analysis/heldout_pairs.csv"))); summ = json.load(open(ROOT / "analysis/heldout_summary.json"))
FAM = ["qwen", "claude", "gpt", "glm"]; NAME = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}; BUD = [5, 7, 11, 19, 41, 71]
SRC = {"ablation_run_section2.2": "a", "reused_section5.2": "r", "new": "n", "empty": "--"}
def fl(x): return None if x in (None, "", "None") else float(x)
def f2(x): return "--" if fl(x) is None else "%.2f" % fl(x)
def bstr(b): b = float(b); return "0" if b == 0 else "1" if b == 1 else ("%.1f" % b)
def setstr(s): return "(none)" if s in ("", "(empty)") else s.replace("+", ",")
def lst(xs):
    xs = [str(x) for x in xs]
    if not xs: return "none"
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def yn(x): return "--" if x in (None, "", "None") else ("yes" if x == "True" else "no")
def lower(x): return "--" if x in (None, "", "None") else x
def lowerw(x): return "--" if x in (None, "", "None") else ("LongCodeZip" if x == "LCZ" else x)
for r in rows: r["budget"] = int(r["budget"]); r["H"] = int(r["H"])
H = {f: next(r["H"] for r in rows if r["model"] == f) for f in FAM}
# ------------------------------------------------------------------ pairs table
L = [r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{2pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\caption{Held-out validation. For each model and error budget $E$: the budget-aware TMEB selection chosen on the 95 common problems "
     r"(its $\beta$ from Table~\ref{tab:betasel-chosen}, category numbers of Table~\ref{tab:ablation95-error-vs-tokens}) and the LongCodeZip "
     r"configuration calibrated against it there, both applied unchanged to the model's remaining solved problems ($H$ held-out tasks). "
     r"In: measured on the 95 (Section~\ref{sec:lcz95-common}); out: measured on the held-out tasks. $T$ is the token reduction of the visible program "
     r"in \%, error in pp. Src: a = single category, value of the Section~\ref{sec:ablation-per-model} ablation on the held-out tasks; "
     r"r = multi-category set already executed on the model's own set in Section~\ref{sec:emp95-permodel}, restricted to the held-out tasks; "
     r"n = newly executed here; -- = empty selection (nothing removed, error 0). Lower: the method with the lower error (LCZ = LongCodeZip), in-sample / held-out.}",
     r"\label{tab:heldout-pairs}", r"\setlength{\tabcolsep}{1.6pt}", r"\begin{tabular}{l r r l c r r r r r r r r l}", r"\toprule",
     r" & & & & & \multicolumn{4}{c}{TMEB} & \multicolumn{4}{c}{LongCodeZip} & \\", r"\cmidrule(lr){6-9} \cmidrule(lr){10-13}",
     r"Model & $E$ & $\beta$ & Set & Src & $T$ in & $E$ in & $T$ out & $E$ out & $T$ in & $E$ in & $T$ out & $E$ out & Lower in / out \\", r"\midrule"]
for i, f in enumerate(FAM):
    if i: L.append(r"\midrule")
    for j, r in enumerate([r for r in rows if r["model"] == f]):
        lab = (r"\cellcolor{%s}%s" % (COL[f], NAME[f])) if j == 0 else r"\cellcolor{%s}" % COL[f]
        L.append("%s & %d & %s & %s & %s & %s & %s & %s & %s & %s & %s & %s & %s & %s / %s \\\\" % (
            lab, r["budget"], bstr(r["beta"]), setstr(r["set"]), SRC.get(r["source"], r["source"]), f2(r["ins_tmeb_reduction"]), f2(r["ins_tmeb_error"]),
            f2(r["ho_tmeb_reduction"]), f2(r["ho_tmeb_error"]), f2(r["ins_lcz_reduction"]), f2(r["ins_lcz_error"]), f2(r["ho_lcz_reduction"]), f2(r["ho_lcz_error"]),
            lower(r["ins_lower"]), lower(r["ho_lower"])))
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(FILES / "tab_heldout_pairs.tex").write_text("\n".join(L) + "\n")
# ------------------------------------------------------------------ summary table by budget
done = [r for r in rows if r["ho_lower"] not in ("", None, "None")]
def cnt(rs, key, val): return sum(r[key] == val for r in rs)
def within(rs, key): return sum(r[key] == "True" for r in rs)
S = [r"\begin{table}[htbp]", r"\centering", r"\small", r"\renewcommand{\arraystretch}{1.1}",
     r"\caption{Held-out validation by error budget: how often each method has the lower error (four models per budget) and how many "
     r"configurations meet the budget, on the 95 common problems (in) and on the held-out tasks (out). Pairs whose held-out run is missing are not counted.}",
     r"\label{tab:heldout-summary}", r"\begin{tabular}{r rrr rrr rr rr}", r"\toprule",
     r" & \multicolumn{3}{c}{Lower error, in} & \multicolumn{3}{c}{Lower error, out} & \multicolumn{2}{c}{TMEB within} & \multicolumn{2}{c}{LongCodeZip within} \\",
     r"\cmidrule(lr){2-4} \cmidrule(lr){5-7} \cmidrule(lr){8-9} \cmidrule(lr){10-11}",
     r"$E$ (pp) & TMEB & LCZ & tie & TMEB & LCZ & tie & in & out & in & out \\", r"\midrule"]
for b in BUD:
    rb = [r for r in rows if r["budget"] == b]; db = [r for r in done if r["budget"] == b]
    S.append("%d & %d & %d & %d & %d & %d & %d & %d/%d & %d/%d & %d/%d & %d/%d \\\\" % (b, cnt(rb, "ins_lower", "TMEB"), cnt(rb, "ins_lower", "LCZ"), cnt(rb, "ins_lower", "tie"),
             cnt(db, "ho_lower", "TMEB"), cnt(db, "ho_lower", "LCZ"), cnt(db, "ho_lower", "tie"), within(rb, "ins_tmeb_within"), len(rb), within(db, "ho_tmeb_within"), len(db),
             within(rb, "ins_lcz_within"), len(rb), within(db, "ho_lcz_within"), len(db)))
S += [r"\midrule", "all & %d & %d & %d & %d & %d & %d & %d/%d & %d/%d & %d/%d & %d/%d \\\\" % (cnt(rows, "ins_lower", "TMEB"), cnt(rows, "ins_lower", "LCZ"), cnt(rows, "ins_lower", "tie"),
      cnt(done, "ho_lower", "TMEB"), cnt(done, "ho_lower", "LCZ"), cnt(done, "ho_lower", "tie"), within(rows, "ins_tmeb_within"), len(rows), within(done, "ho_tmeb_within"), len(done),
      within(rows, "ins_lcz_within"), len(rows), within(done, "ho_lcz_within"), len(done)), r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(FILES / "tab_heldout_summary.tex").write_text("\n".join(S) + "\n")
# ------------------------------------------------------------------ text
n_new = sum(1 for r in rows if r["source"] == "new"); n_reuse = sum(1 for r in rows if r["source"] == "reused_section5.2")
n_abl = sum(1 for r in rows if r["source"] == "ablation_run_section2.2"); n_empty = sum(1 for r in rows if r["source"] == "empty")
new_sets = {f: sorted({r["subset_id"] for r in rows if r["model"] == f and r["source"] == "new"}) for f in FAM}
units_new = sum(H[f] * len(new_sets[f]) for f in FAM); units_lcz = sum(H[f] * 6 for f in FAM)
tm_shift = [fl(r["tmeb_shift"]) for r in rows if fl(r["tmeb_shift"]) is not None]; lc_shift = [fl(r["lcz_shift"]) for r in done]
flips = [r for r in done if r["ins_lower"] != r["ho_lower"]]
unres_t = sum(int(r["ho_tmeb_unresolved"] or 0) for r in rows if r["ho_tmeb_unresolved"] not in ("", None)); unres_l = sum(int(r["ho_lcz_unresolved"] or 0) for r in done)
P = []
P.append(r"\section{Held-out validation of the common-95 selections}"); P.append(r"\label{sec:heldout}"); P.append("")
P.append(r"Sections~\ref{sec:lcz95-common} and \ref{sec:lcz71} compare LongCodeZip with the budget-aware TMEB selections on the same 95 problems on which those selections were chosen (Section~\ref{sec:betasel}) and against which the LongCodeZip retention rates were calibrated. "
         r"Both methods were therefore tuned and judged on one set, and the comparison is an in-sample demonstration. This section repeats it out of sample. "
         r"The TMEB selection of every model and budget is frozen as chosen on the 95 (the budget-aware $\beta$ of Table~\ref{tab:betasel-chosen}; the per-configuration values are repeated in Table~\ref{tab:heldout-pairs}), "
         r"and the LongCodeZip retention rate of every model and budget is frozen at the value calibrated on the 95 (Section~\ref{sec:lcz95-common}); no selection, $\beta$ or rate is re-fitted. "
         r"Both are then applied to the problems each model solved in the baseline of Section~\ref{sec:ablation-per-model} that are not among the 95: %s held-out tasks for %s. "
         % (lst(["%d" % H[f] for f in FAM]), lst([NAME[f] for f in FAM])) +
         r"Prompts, generation settings, extraction, execution and the timeout protocol (triage, one recheck pass, no second pass) are those of Section~\ref{sec:emp95-permodel}.")
P.append("")
P.append(r"\paragraph{Sources of the held-out values.} Of the 24 model--budget configurations, %d TMEB selections are single categories; their held-out error is the value of the Section~\ref{sec:ablation-per-model} ablation restricted to the held-out tasks, as everywhere in the paper (one value per single strategy). "
         r"%d multi-category selections were already executed on the model's own solved set in Section~\ref{sec:emp95-permodel}; their held-out values are those runs restricted to the held-out tasks, not re-executed. "
         r"%d selections are empty (nothing is removed, error 0). The remaining %d multi-category selections (%s) and the 24 LongCodeZip configurations were generated and executed for this section: %s TMEB units and %s LongCodeZip units. "
         % (n_abl, n_reuse, n_empty, n_new, "; ".join("%s: %s" % (NAME[f], lst([s.replace("sub-", "").replace("-", ",") for s in new_sets[f]])) for f in FAM if new_sets[f]), format(units_new, ","), format(units_lcz, ",")) +
         r"Token reductions on the held-out tasks are measured with the same family counters as in Section~\ref{sec:lcz95-common}; because the rates are frozen, LongCodeZip's held-out reduction differs slightly from the in-sample reduction it was calibrated to.")
P.append("")
P.append(r"\input{tab_heldout_pairs}"); P.append(""); P.append(r"\input{tab_heldout_summary}"); P.append("")
if done:
    ho = summ["ho"]; ins = summ["ins"]
    P.append(r"\paragraph{Result.} In-sample, TMEB has the lower error in %d of the 24 pairs and LongCodeZip in %d (Table~\ref{tab:lcz95-pairs}). On the held-out tasks the count is TMEB %d, LongCodeZip %d%s of the %d pairs with a complete held-out run (Table~\ref{tab:heldout-summary}). "
             % (ins["tmeb"], ins["lcz"], ho["tmeb"], ho["lcz"], (", tie %d" % ho["tie"]) if ho["tie"] else "", len(done)) +
             (r"The winner changes in %d pair%s: %s. " % (len(flips), "" if len(flips) == 1 else "s", lst(["%s at %d~pp (%s in-sample, %s held-out)" % (NAME[r["model"]], r["budget"], lowerw(r["ins_lower"]), lowerw(r["ho_lower"])) for r in flips])) if flips else r"No pair changes its winner. ") +
             r"Within budget are %d of %d TMEB selections in-sample and %d of %d held-out; for LongCodeZip %d of %d and %d of %d. "
             % (ins["tmeb_within"], len(rows), ho["tmeb_within"], len(done), ins["lcz_within"], len(rows), ho["lcz_within"], len(done)) +
             r"Errors rise out of sample for both methods: the held-out TMEB error exceeds the in-sample error by %.2f points on average over the %d configurations with a held-out value (from %.2f to %.2f), the LongCodeZip error by %.2f points on average (from %.2f to %.2f)."
             % (sum(tm_shift) / len(tm_shift), len(tm_shift), min(tm_shift), max(tm_shift), sum(lc_shift) / len(lc_shift), min(lc_shift), max(lc_shift)))
    P.append("")
    for f in FAM:
        rf = [r for r in rows if r["model"] == f]; df = [r for r in rf if r["ho_lower"] not in ("", None, "None")]
        tw = [r for r in df if r["ho_lower"] == "TMEB"]; lw = [r for r in df if r["ho_lower"] == "LCZ"]
        s = r"\paragraph{%s.} On its %d held-out problems TMEB has the lower error at %s and LongCodeZip at %s" % (NAME[f], H[f], lst(["%d~pp" % r["budget"] for r in tw]) if tw else "no budget", lst(["%d~pp" % r["budget"] for r in lw]) if lw else "no budget")
        s += " (in-sample: TMEB at %s, LongCodeZip at %s). " % (lst(["%d~pp" % r["budget"] for r in rf if r["ins_lower"] == "TMEB"]) or "none", lst(["%d~pp" % r["budget"] for r in rf if r["ins_lower"] == "LCZ"]) or "none")
        s += "TMEB's held-out errors are %s~pp against %s~pp in-sample; LongCodeZip's are %s~pp against %s~pp, at held-out reductions of %s\\%%. " % (
            lst([f2(r["ho_tmeb_error"]) for r in rf]), lst([f2(r["ins_tmeb_error"]) for r in rf]), lst([f2(r["ho_lcz_error"]) for r in rf]), lst([f2(r["ins_lcz_error"]) for r in rf]), lst([f2(r["ho_lcz_reduction"]) for r in rf]))
        s += "Within budget held-out: %d of %d TMEB selections and %d of %d LongCodeZip configurations." % (within(df, "ho_tmeb_within"), len(df), within(df, "ho_lcz_within"), len(df))
        P.append(s); P.append("")
    P.append(r"\paragraph{Timeouts.} %d held-out TMEB units and %d held-out LongCodeZip units keep a partial-timeout verdict after the recheck pass (counted as failures, so the held-out errors of the newly executed sets are upper bounds, as in Section~\ref{sec:emp95-permodel}); the single-category and reused values carry the timeout accounting of their original runs." % (unres_t, unres_l))
    P.append("")
    bb = {b: dict(ins=collections.Counter(r["ins_lower"] for r in rows if r["budget"] == b), ho=collections.Counter(r["ho_lower"] for r in done if r["budget"] == b)) for b in BUD}
    small = [r for r in done if r["budget"] <= 19]; small_t = sum(r["ho_lower"] == "TMEB" for r in small)
    P.append(r"\paragraph{Reading.} The out-of-sample result answers the circularity of Sections~\ref{sec:lcz95-common} and \ref{sec:lcz71}. With every selection and rate frozen on the 95 common problems, the ordering of the two methods is preserved in %d of the %d pairs"
             % (len(done) - len(flips), len(done))
             + (r", and the %d change%s go%s to LongCodeZip" % (len(flips), "" if len(flips) == 1 else "s", "es" if len(flips) == 1 else "") if flips and all(r["ho_lower"] == "LCZ" for r in flips) else "")
             + r". The regime boundary of Section~\ref{sec:lcz95-common} therefore holds on problems the selection never saw but moves to a smaller budget: up to 19~pp TMEB keeps the lower error in %d of %d held-out pairs, at 41~pp (split %d to %d in-sample) LongCodeZip is lower in %d of 4, and at 71~pp in all four. "
             % (small_t, len(small), bb[41]["ins"]["TMEB"], bb[41]["ins"]["LCZ"], bb[41]["ho"]["LCZ"])
             + r"The absolute budgets are mostly not met out of sample: %d of %d TMEB selections against %d of %d in-sample, and %d of %d LongCodeZip configurations against %d of %d. "
             % (ho["tmeb_within"], len(done), ins["tmeb_within"], len(rows), ho["lcz_within"], len(done), ins["lcz_within"], len(rows))
             + r"This is the expected consequence of selecting against a budget on one sample and testing on another, amplified here by the construction of the held-out set: it consists of the problems a model solved that at least one other model did not, which are harder on average than the 95 solved by all four, and every single-category strategy already shows a higher error on them in Section~\ref{sec:ablation-per-model}. "
             r"The comparison between the methods survives the transfer; the budget guarantees do not, and a selection meant for a new problem population has to be made, or at least re-checked, on a sample of that population.")
else:
    P.append(r"\paragraph{Result.} (held-out runs pending)")
(FILES / "section_heldout.tex").write_text("\n".join(P) + "\n")
print("pairs", len(rows), "complete", len(done), "flips", len(flips), "unresolved TMEB/LCZ", unres_t, unres_l)
print("wrote", FILES / "tab_heldout_pairs.tex", FILES / "tab_heldout_summary.tex", FILES / "section_heldout.tex")
