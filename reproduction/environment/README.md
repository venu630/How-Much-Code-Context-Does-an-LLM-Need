# Environment

## What the study ran on

`study_environment_report.txt` is the environment capture the benchmark
pipeline wrote at stage 0: host, kernel, CPU and memory, GPUs, Python version,
installed package versions and the sandbox safety checks. It is the machine
description for every locally served model run (Qwen and GLM via Ollama) and
for every evaluation.

Two further records pin execution details:

* `../../configs/<model>/*.json` — per-model identity, decoding parameters,
  client library and version, timeouts, and which parameters were deliberately
  not sent.
* `../../token_measurement/configs/*.json` — tokenizer identity, pinned
  revision, library, and whether special tokens or a chat template were applied.

## What you need to re-run the offline steps

`requirements.txt`. Everything in `REPRODUCE.md` marked
`NO MODEL EXECUTION REQUIRED` runs on a normal CPU machine; no GPU is needed.
`scipy >= 1.9` is the one hard constraint, because the exact MILP uses
`scipy.optimize.milp` (HiGHS).

## What you need to re-run the model steps

Steps marked `MODEL/API EXECUTION REQUIRED` additionally need:

* `ollama` with `qwen3-coder-next:q8_0` and `MichelRosselli/GLM-4.5-Air:Q5_K_M`
  pulled, served at `127.0.0.1:11434` with `OLLAMA_CONTEXT_LENGTH=32768`, for
  the two local models;
* `ANTHROPIC_API_KEY` and the `anthropic` Python SDK for Claude Sonnet 4.6;
* `OPENAI_API_KEY` and the `openai` Python SDK for GPT-5.4-mini.

No credentials are included in this package. The configs name only the
environment variable each script reads.

## Path portability

The historical records in this package carry the absolute paths of the machine
the study ran on. See "Portability limitations" in
`../../exclusions/EXCLUDED_ARTIFACTS.md`. Scripts you re-run will need their
root path pointed at your checkout.
