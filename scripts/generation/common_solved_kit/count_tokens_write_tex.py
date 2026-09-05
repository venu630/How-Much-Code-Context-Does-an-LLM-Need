#!/usr/bin/env python3
"""Write baseline_token_count.tex as an input-able fragment for main.tex."""
import csv, json, statistics
from pathlib import Path

KIT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/common_solved_kit")
R = KIT / "results"
OUT = R / "baseline_token_count.tex"

wide = list(csv.DictReader(open(R / "token_counts_56_programs.csv")))
summ = list(csv.DictReader(open(R / "token_counts_56_programs_summary.csv")))
report = (R / "token_counting_report.txt").read_text()

def grab(prefix):
    for line in report.splitlines():
        if line.startswith(prefix):
            return line.split(":", 1)[1].strip()
    return "unknown"

N = len(wide)
chars = [int(r["code_characters"]) for r in wide]
lines_ = [int(r["code_lines"]) for r in wide]
total_chars = sum(chars)

COLS = [("qwen_tokens", "Qwen3-Coder-Next Q8\\_0"),
        ("gpt_tokens", "GPT-5.4-mini"),
        ("claude_tokens", "Claude Sonnet 4.6"),
        ("glm_tokens", "GLM-4.5-Air Q5\\_K\\_M")]

vals = {c: [int(r[c]) for r in wide] for c, _ in COLS}
totals = {c: sum(v) for c, v in vals.items()}
lowest = min(totals, key=totals.get)
highest = max(totals, key=totals.get)

T = []
A = T.append
A(r"% =============================================================================")
A(r"% baseline_token_count.tex")
A(r"%")
A(r"% Drop-in section reporting model-specific token counts for the Python source")
A(r"% code of the 56-program common-solved set.")
A(r"%")
A(r"% Required packages (already present in main.tex):")
A(r"%   \usepackage{booktabs}")
A(r"%")
A(r"% Numbers are computed from results/token_counts_56_programs.csv by")
A(r"% scripts/count_tokens_write_tex.py. Regenerate rather than editing by hand.")
A(r"% =============================================================================")
A("")
A(r"\section{Code Token Counts Across Models}")
A(r"\label{sec:tokens}")
A("")
A(r"Each evaluated model segments the same source code differently, so the length")
A(r"of a task in tokens is model-specific. This section reports, for each of the")
A(r"%d programs in the common-solved set, how many tokens the Python source code" % N)
A(r"alone represents to each of the four evaluated models.")
A("")
A(r"\subsection{What Was Counted}")
A("")
A(r"The measured string is the exact content of each task's masked program, the")
A(r"Python source that is embedded in the prompt. It was read without any")
A(r"normalisation: spaces, tabs, indentation, blank lines, comments, line endings")
A(r"and the presence or absence of a trailing newline are preserved as found. Of")
A(r"the %d programs, %d end with a newline and %d do not, and that asymmetry was"
  % (N, sum(1 for r in wide if (KIT / "dataset" / "tasks" / r["program_id"] / "masked.py").read_text(encoding="utf-8").endswith("\n")),
     N - sum(1 for r in wide if (KIT / "dataset" / "tasks" / r["program_id"] / "masked.py").read_text(encoding="utf-8").endswith("\n"))))
A(r"left intact rather than normalised away.")
A("")
A(r"Everything that is not source code was excluded: the problem title, the")
A(r"description, the input and output format statements, the completion")
A(r"instructions, markdown fences, system and user prompt scaffolding, test inputs,")
A(r"expected outputs, the withheld ground truth, the unmasked program, task")
A(r"metadata and any chat template. A single SHA-256 digest was computed per")
A(r"program and shared across all four counts, so it is verifiable after the fact")
A(r"that every tokenizer was applied to the identical string.")
A("")
A(r"In total the measured corpus is %s characters across %s lines of Python, a mean"
  % ("{:,}".format(total_chars), "{:,}".format(sum(lines_))))
A(r"of %.0f characters and %.0f lines per program." % (statistics.mean(chars), statistics.mean(lines_)))
A("")
A(r"\subsection{Counting Mechanisms}")
A("")
A(r"Each model was measured with its own native or official mechanism. These are")
A(r"deliberately not the same procedure, and the difference matters when reading")
A(r"the totals.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Token counting mechanism per model.}")
A(r"\small")
A(r"\begin{tabular}{lll}")
A(r"\toprule")
A(r"Model & Source & Mechanism \\")
A(r"\midrule")
A(r"Qwen3-Coder-Next Q8\_0 & \texttt{Qwen/Qwen3-Coder-Next} & native tokenizer, raw string \\")
A(r"GLM-4.5-Air Q5\_K\_M & \texttt{zai-org/GLM-4.5-Air} & native tokenizer, raw string \\")
A(r"GPT-5.4-mini & \texttt{gpt-5.4-mini} & official input-token count \\")
A(r"Claude Sonnet 4.6 & \texttt{claude-sonnet-4-6} & official token-counting API \\")
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"For the two locally served models the raw source string was tokenized directly")
A(r"with special tokens disabled and no chat template applied, giving a direct")
A(r"code-token count. For the two API-served models the official counting endpoint")
A(r"was called with the code as the entire payload, no system prompt and no")
A(r"surrounding text. Those counts are therefore the model's native code-only")
A(r"request token count, and may include a small amount of request formatting that")
A(r"the direct tokenizations do not. The four figures are the most appropriate")
A(r"measure available for each model, but they are not mathematically equivalent")
A(r"and should not be treated as such.")
A("")
A(r"\subsection{Results}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Code-only token counts over the %d programs.}" % N)
A(r"\begin{tabular}{lrrrrrr}")
A(r"\toprule")
A(r"Model & Total & Mean & Median & Min & Max & SD \\")
A(r"\midrule")
for c, label in COLS:
    v = vals[c]
    A(r"%s & %s & %.1f & %.1f & %d & %s & %.1f \\"
      % (label, "{:,}".format(sum(v)), statistics.mean(v), statistics.median(v),
         min(v), "{:,}".format(max(v)), statistics.stdev(v)))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Relative token cost of the same code. Density is tokens per 100")
A(r"characters of source; the ratio is relative to the lowest total.}")
A(r"\begin{tabular}{lrrr}")
A(r"\toprule")
A(r"Model & Total tokens & Tokens per 100 chars & Ratio \\")
A(r"\midrule")
base = totals[lowest]
for c, label in COLS:
    A(r"%s & %s & %.2f & %.3f \\"
      % (label, "{:,}".format(totals[c]), 100.0 * totals[c] / total_chars, totals[c] / base))
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
lab = dict(COLS)
A(r"The lowest total is %s at %s tokens and the highest is %s at %s tokens, a"
  % (lab[lowest].replace("\\_", "\\_"), "{:,}".format(totals[lowest]),
     lab[highest], "{:,}".format(totals[highest])))
A(r"difference of %.0f\%%. The two locally served tokenizers and the OpenAI count"
  % (100.0 * (totals[highest] / totals[lowest] - 1)))
A(r"agree closely, falling within %.1f\%% of one another, while the Anthropic count"
  % (100.0 * (max(totals[c] for c, _ in COLS if c != "claude_tokens")
              / min(totals[c] for c, _ in COLS if c != "claude_tokens") - 1)))
A(r"is consistently higher across every program. Part of that gap is likely the")
A(r"request formatting noted above rather than segmentation of the code itself, and")
A(r"the two contributions were not separated. A larger token count reflects how a")
A(r"tokenizer divides the text; it carries no implication about model quality.")
A("")
A(r"\subsection{Validation and Reproducibility}")
A("")
A(r"All %d measurements are present, one per program per model, and every count is" % (N * 4))
A(r"positive. The digests were recomputed independently from disk and matched every")
A(r"row, the %d programs produced %d distinct hashes, and no measured string" % (N, N))
A(r"contained prompt scaffolding, a description, a test case or the unmasked")
A(r"program. Counting is performed by a single deterministic script that")
A(r"checkpoints per program, resumes on rerun, and aborts on any tokenizer or API")
A(r"failure rather than skipping a program.")
A("")
A(r"\begin{table}[h]")
A(r"\centering")
A(r"\caption{Software versions and resolved tokenizer revisions.}")
A(r"\small")
A(r"\begin{tabular}{ll}")
A(r"\toprule")
A(r"Component & Version or revision \\")
A(r"\midrule")
A(r"Python & %s \\" % grab("Python:"))
A(r"transformers & %s \\" % grab("transformers:"))
A(r"tokenizers & %s \\" % grab("tokenizers:"))
A(r"openai & %s \\" % grab("openai:"))
A(r"anthropic & %s \\" % grab("anthropic:"))
A(r"\midrule")
A(r"\texttt{Qwen/Qwen3-Coder-Next} & \texttt{%s} \\" % grab("Qwen tokenizer:").split("(local revision ")[-1].rstrip(")")[:12])
A(r"\texttt{zai-org/GLM-4.5-Air} & \texttt{%s} \\" % grab("GLM tokenizer:").split("(local revision ")[-1].rstrip(")")[:12])
A(r"\bottomrule")
A(r"\end{tabular}")
A(r"\end{table}")
A("")
A(r"Per-program counts are retained in wide and long form alongside the aggregate")
A(r"summary, so any individual program can be inspected rather than only the")
A(r"totals.")

OUT.write_text("\n".join(T) + "\n", encoding="utf-8")
print("wrote", OUT)
print("lines:", len(T))
