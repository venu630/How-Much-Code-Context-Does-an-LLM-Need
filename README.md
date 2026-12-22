# How Much Code Context Does an LLM Need?

**Replication package for _Measuring and Optimizing Input-Token Compression for Code Completion_.**

This study asks how much code context can be removed while an LLM still fills in missing code correctly. The package contains the datasets, reported results, and experiment code.

**588 Python problems · 200 test inputs per problem · 4 models · 11 removal strategies**

## Start here

- **Explore the data:** open [Main_Dataset_588](Main_Dataset_588/).
- **Read the results:** open [Baseline_Results](Baseline_Results/) and [Ablation](Ablation/).
- **Explore the experiments:** use the folder guide below.

## Folder guide

| Folder | What it contains |
|---|---|
| [Main_Dataset_588](Main_Dataset_588/) | All 588 problems, code, prompts, inputs, and expected outputs. |
| [Common_Dataset_95](Common_Dataset_95/) | The 95 problems solved by all four models. |
| [Model_Own_Solved_Set](Model_Own_Solved_Set/) | Each model’s solved problems and saved answers. |
| [Baseline_Results](Baseline_Results/) | Results with full code context. |
| [Ablation](Ablation/) | Results after removing one kind of context. |
| [Heuristic_Optimization](Heuristic_Optimization/) | Code and saved results for choosing combinations of removals. |
| [Beta_Selection](Beta_Selection/) | Code and results for choosing the error-model parameter β. |
| [Empirical_Validation](Empirical_Validation/) | Model runs that check the selected combinations. |
| [Dataset_Pipeline](Dataset_Pipeline/) | Code and records showing how the dataset was built. |
| [Execution_Environment](Execution_Environment/) | Hardware, software, and model settings. |

## Models and datasets

| Model | Solved out of 588 |
|---|---:|
| Claude Sonnet 4.6 | 309 |
| Qwen3-Coder-Next Q8_0 | 205 |
| GPT-5.4-mini | 200 |
| GLM-4.5-Air Q5_K_M | 161 |

A problem is solved only when the completed program passes all 200 test inputs. The model sets overlap; all include the common 95 problems.

## Using the package

Each problem contains code with a `[MASK]` marking the missing section. The model fills that section, and its answer is checked against the supplied inputs and expected outputs.

You can inspect the datasets and saved results directly. To rerun scripts, start with [Execution_Environment](Execution_Environment/). Before running the scripts, update the file paths and model access settings for your machine.

## Citation and data source

Please cite the paper when using this package. Citation details are in [CITATION.cff](CITATION.cff).

The Python problems come from Project CodeNet (CDLA-Permissive-2.0).
