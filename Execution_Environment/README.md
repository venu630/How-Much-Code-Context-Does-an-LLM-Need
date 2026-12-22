# Execution Environment

This page records the hardware and software used for the experiments.

| Item | Setting |
|---|---|
| GPUs | 4 NVIDIA L40S GPUs, 46 GB each |
| Local model server | `llama-server` from Ollama 0.34.4; prompt cache disabled |
| Python | 3.12.3 |
| Program libraries | numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx, sortedcontainers |
| Model libraries | transformers 5.12.1, tokenizers 0.22.2 |
| API clients | OpenAI 2.43.0, Anthropic 0.115.0 |
| Exact solver | HiGHS 1.16 |
| Context limit | 32,768 tokens |
| Output limit | 2,048 tokens |
| Test timeout | 8 seconds per input |

Programs use `PYTHONHASHSEED=0` and one thread per numerical library.

## Model settings

| Model | Identifier | Settings |
|---|---|---|
| Qwen | `qwen3-coder-next:q8_0` | temperature 0, seed 42, top_k 1, top_p 1 |
| GLM | `MichelRosselli/GLM-4.5-Air:Q5_K_M` | temperature 0, seed 42, top_k 1, top_p 1 |
| Claude | `claude-sonnet-4-6` | temperature 0, max_tokens 2048 |
| GPT | `gpt-5.4-mini` | temperature 0, top_p 1, seed 42, max_completion_tokens 2048 |

Input generators were written using Claude Opus 5.5 (`claude-opus-5-5`, high effort) and Hypothesis, with 60 validation draws and one repair round.

The experiment folders contain request settings in `configs/` and saved request details alongside model answers. Check those files for the settings of a specific run.

Some scripts use original server paths. Set the paths, dependencies, and model access for your machine before running them.

Solver timings are in [runtime_milp_vs_heuristic.csv](../Heuristic_Optimization/runtime/runtime_milp_vs_heuristic.csv).
