# Dataset Pipeline

This folder shows how the [588-problem dataset](../Main_Dataset_588/) was built from Project CodeNet.

The process selects Python programs, hides one code section, and creates 200 test inputs for each accepted problem. It starts with about 3.3 million files, selects 1,212 candidate problems, and keeps 588.

| Folder | Contents |
|---|---|
| `corpus_filtering_and_masking/` | Code and reports for selecting programs and hiding code. |
| `tasks/` | The 1,212 candidate problems, including those later excluded. |
| `statements/`, `seeds/` | Problem descriptions and sample inputs. |
| `strategies/`, `inputs/` | Input generators and generated tests. |
| `mutation/` | Modified programs and results used to check test quality. |
| `scripts/` | Code for building and checking the dataset. |
| `results/`, `logs/` | Saved summaries and execution records. |

The original CodeNet archive is not included. Scripts may need their original server paths updated before use.
