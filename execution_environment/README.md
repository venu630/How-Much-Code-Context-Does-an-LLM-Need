# Execution environment, model configuration and solver runtime

This folder holds the material that Sections 4.2 and 7.3 of the paper refer to the repository for: the hardware,
serving software, client libraries and per-model identifiers and decoding parameters used for every experiment, and
the runtime of the exact MILP against the heuristics.

## Execution environment

| Component | Value |
|---|---|
| Accelerators | 4 × NVIDIA L40S, 46 GB each |
| Local serving | `llama-server` bundled with Ollama 0.34.4, launched directly on the four devices with the prompt cache disabled (`--no-cache-prompt --cache-ram 0`); weights verified by SHA-256 against the Ollama blob digests |
| Server context length | 32,768 |
| Program execution | Python 3.12.3 with numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx and sortedcontainers; `PYTHONHASHSEED=0`; all numerical thread pools limited to one thread; 8-second limit per input |
| Input generation | Claude Opus 5.5 (`claude-opus-5-5`, effort high) writing Hypothesis strategy modules; 60 validation draws, one repair round |
| Exact solver | HiGHS 1.16; every solution verified against exhaustive enumeration in exact rational arithmetic |
| Python / `transformers` / `tokenizers` | 3.12.3 / 5.12.1 / 0.22.2 |
| OpenAI / Anthropic clients | 2.43.0 / 0.115.0 |

## Model configuration

| Model | Identifier | Sampling |
|---|---|---|
| Qwen3-Coder-Next Q8_0 | `qwen3-coder-next:q8_0` | temp 0, seed 42, top_k 1, top_p 1 |
| GLM-4.5-Air Q5_K_M | `MichelRosselli/GLM-4.5-Air:Q5_K_M` | temp 0, seed 42, top_k 1, top_p 1 |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` | temp 0, max_tokens 2048 |
| GPT-5.4-mini | `gpt-5.4-mini` | temp 0, top_p 1, seed 42, max_completion_tokens 2048 |

The request parameters of every run are also recorded next to the results: each `configs/*.json` in the
experiment folders gives the model identifier, the parameters and the client library, and each
`generation/<family>/<set>/<task>/generation_metadata.json` gives what was sent for that one request.

## Solver runtime

Per-configuration runtime in milliseconds of the exact MILP (HiGHS, model construction and solving) and of the
heuristics, averaged over the 30 (common-solved set) or 25 (own solved set) configurations of each model and
problem. Speedup is the MILP time divided by the heuristic time.

| Model | Problem | Common-solved set: MILP (ms) | Heuristic (ms) | Speedup | Own solved set: MILP (ms) | Heuristic (ms) | Speedup |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3-Coder-Next | TMEB | 4.265 | 0.0139 | 307× | 4.154 | 0.0131 | 317× |
| | EMTT | 7.915 | 0.1623 | 49× | 7.252 | 0.1263 | 57× |
| Claude Sonnet 4.6 | TMEB | 4.144 | 0.0149 | 277× | 3.496 | 0.0120 | 290× |
| | EMTT | 7.501 | 0.1357 | 55× | 7.470 | 0.1181 | 63× |
| GPT-5.4-mini | TMEB | 4.863 | 0.0125 | 390× | 3.219 | 0.0102 | 316× |
| | EMTT | 7.514 | 0.1322 | 57× | 6.402 | 0.1072 | 60× |
| GLM-4.5-Air | TMEB | 3.864 | 0.0105 | 366× | 3.613 | 0.0086 | 419× |
| | EMTT | 7.532 | 0.1307 | 58× | 6.921 | 0.1110 | 62× |
| **All models** | TMEB | 4.284 | 0.0130 | 331× | 3.621 | 0.0110 | 329× |
| | EMTT | 7.615 | 0.1402 | 54× | 7.011 | 0.1157 | 61× |

The measurements behind this table are in
[`../optimization/runtime/runtime_milp_vs_heuristic.csv`](../optimization/runtime/runtime_milp_vs_heuristic.csv),
produced by `time_milp_vs_heuristic.py` in the same folder.
