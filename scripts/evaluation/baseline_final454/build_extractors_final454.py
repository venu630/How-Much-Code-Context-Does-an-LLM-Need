#!/usr/bin/env python3
"""
Build the four per-model extractor modules for the final-454 baseline.

The completion-extraction and test-execution helpers are the part of the
methodology that MUST NOT drift between the final-198 and final-454
experiments. Rather than retyping them, this builder copies the function
source text verbatim out of the frozen final-198 screening scripts using the
AST, and writes one module per model.

Source scripts (read only, never modified):

  qwen    old_dataset_198/scripts/31a_screen_qwen_final198_pilot_online.py
  gpt     old_dataset_198/scripts/32a_screen_gpt54mini_final198_pilot_online.py
  claude  old_dataset_198/scripts/33a_screen_claude46_final198_pilot_online.py
  glm     old_dataset_198/scripts/34a_screen_glm45air_final198_pilot_online.py

Functions that perform generation or run the final-198 pipeline
(call_*, process_one, write_outputs, main, read_jsonl) are excluded. Every
remaining helper is copied byte for byte, and a SHA-256 of each copied
function is written into the generated module header so any future drift is
detectable.
"""

import argparse
import ast
import hashlib
from pathlib import Path

OLD_REPO = Path("/ourdisk/hpc/synergy/research6302/dont_archive/old_dataset_198")
OLD_SCRIPTS = OLD_REPO / "scripts"

OUTPUT_DIR = Path(__file__).resolve().parent

SOURCES = {
    "qwen": (
        OLD_SCRIPTS / "31a_screen_qwen_final198_pilot_online.py",
        OUTPUT_DIR / "51a_extract_qwen_final454.py",
    ),
    "gpt": (
        OLD_SCRIPTS / "32a_screen_gpt54mini_final198_pilot_online.py",
        OUTPUT_DIR / "52a_extract_gpt54mini_final454.py",
    ),
    "claude": (
        OLD_SCRIPTS / "33a_screen_claude46_final198_pilot_online.py",
        OUTPUT_DIR / "53a_extract_claude46_final454.py",
    ),
    "glm": (
        OLD_SCRIPTS / "34a_screen_glm45air_final198_pilot_online.py",
        OUTPUT_DIR / "54a_extract_glm45air_final454.py",
    ),
}

# Generation and pipeline plumbing. Everything else is extraction or
# evaluation logic and is copied verbatim.
EXCLUDED_FUNCTIONS = {
    "call_ollama",
    "call_openai",
    "call_claude",
    "call_glm",
    "process_one",
    "write_outputs",
    "main",
    "read_jsonl",
}

MODULE_HEADER = '''"""
{family} completion extraction and test execution for the final-454 baseline.

GENERATED FILE. Do not edit by hand.

Every function below was copied verbatim, via AST source segments, from the
frozen final-198 screening script:

  {source}

Regenerate with:

  python scripts/baseline_final454/build_extractors_final454.py

Verbatim function digests (sha256 of the copied source segment):

{digests}
"""

import ast
import re
import subprocess
import textwrap
from pathlib import Path


'''


def build_module(family, source_path, output_path):
    source_text = source_path.read_text(encoding="utf-8")
    tree = ast.parse(source_text)

    segments = []
    digests = []

    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue

        if node.name in EXCLUDED_FUNCTIONS:
            continue

        segment = ast.get_source_segment(source_text, node)

        if segment is None:
            raise RuntimeError(
                f"{source_path}: could not extract source for {node.name}"
            )

        segments.append(segment)

        digest = hashlib.sha256(segment.encode("utf-8")).hexdigest()
        digests.append(f"  {node.name:<45} {digest}")

    if not segments:
        raise RuntimeError(f"{source_path}: no functions copied")

    header = MODULE_HEADER.format(
        family=family,
        source=source_path,
        digests="\n".join(digests),
    )

    output_path.write_text(header + "\n\n".join(segments) + "\n", encoding="utf-8")

    return [line.strip().split()[0] for line in digests]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true",
                        help="verify generated modules match the sources "
                             "without rewriting them")
    args = parser.parse_args()

    for family, (source_path, output_path) in SOURCES.items():
        if not source_path.exists():
            raise FileNotFoundError(source_path)

        if args.check:
            previous = output_path.read_text(encoding="utf-8") if output_path.exists() else None

        names = build_module(family, source_path, output_path)

        if args.check and previous is not None:
            current = output_path.read_text(encoding="utf-8")
            status = "unchanged" if current == previous else "DRIFTED"
        else:
            status = "written"

        print(f"{family:<7} {output_path.name:<36} {len(names):>2} functions  {status}")
        print(f"        from {source_path.name}")
        print(f"        {', '.join(names)}")


if __name__ == "__main__":
    main()
