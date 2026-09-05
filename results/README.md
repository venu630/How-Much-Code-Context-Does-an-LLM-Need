# Results

| Path | Contents |
|---|---|
| `tables/latex/` | The LaTeX sources the paper compiles. Each file contains the final, reported form of every table in that section, and carries a header comment naming the script and CSV its numbers came from. `00_main_document_section_order.tex` records the order in which the paper includes them. `final_model_milp_results.tex` is the standalone extract that holds the four per-model MILP-versus-heuristic comparisons. |
| `figures/` | The fifteen released figures, as PDF (the form the paper uses) and PNG. |
| `machine_readable/INDEX.csv` | One row per reported table and figure: `kind`, `paper_section`, `label`, `caption`, `data_path`, `script_path`, `output_path`. This is the map from a number in the paper to the file it came from. |
| `summaries/` | Narrative reports produced alongside the tables. |

## Why the data is not duplicated here

Every table and figure is backed by machine-readable data, but that data lives
with the experiment that produced it — under `experiments/`,
`token_measurement/`, `optimization/`, `benchmark/` and `category_ablation/`.
Keeping one canonical copy avoids two files drifting apart.
`machine_readable/INDEX.csv` is the index into them.

## One documented gap

The MILP columns of the four `*_compare_with_milp.tex` grids were transcribed
from solver output into the LaTeX table; the study did not write them to a
separate CSV. The formulations that produce them are released
(`optimization/milp/`) and re-running them regenerates the grids. This is
recorded in `../exclusions/EXCLUDED_ARTIFACTS.md`.
