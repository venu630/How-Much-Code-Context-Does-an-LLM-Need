"""
gpt completion extraction and test execution for the final-454 baseline.

GENERATED FILE. Do not edit by hand.

Every function below was copied verbatim, via AST source segments, from the
frozen final-198 screening script:

  <SERVER_PARENT>/old_dataset_198/scripts/32a_screen_gpt54mini_final198_pilot_online.py

Regenerate with:

  python scripts/baseline_final454/build_extractors_final454.py

Verbatim function digests (sha256 of the copied source segment):

  safe_read                                     882651d9e0ed3934de665508bfba1dc2d9300f9677f0a0edd4ed85a9d18c0e0f
  normalize_output                              209f58fe8906e504d3914e3007e66717b709a0c3ddd9a7184fb00eba719b17f3
  remove_ansi_and_control                       b99abc8d330d8832dd7be7216220b074b2e90cc3558807a4bafd87968d58d635
  extract_code_from_completion                  3e172fe0dbea22f97d83dfb1b22f7ef5837f06456e7e9cc696ac7fe0a7d691f5
  mask_line_indent                              907f6c5f960dd8243e8afcc322185287e0a9a92b9284a0f455c26817347c8570
  prefix_with_indent                            a4b8cd9286dbfe7381bf69b5f066042532fd15b9564030530a9d970309e5d0c0
  smart_reindent_mixed_first_line               e81ae7f9dd780fba13a811249bafbf242d65299a4985f49d3c6328c4c363bb34
  replace_mask_line                             7e89d5186bb4499ffcfdf906cc0a507ce6b245f7a416d1b50b25470e780c2740
  rebase_first_indent_to_mask_indent            e24acc8440b0dbdc25dfeb35ba86dd4800ea25d11d5001a2b68b345bed5084f6
  first_indent_level_to_mask_preserve_rest      9cd1b90a9cd40175a6fb6a9a7347199faa2212707ad01527ed2dd98ba3e8210f
  make_variants                                 97e9678f7177d0363aad1f121d8d5cb9f881754053999765101bd08372e7746b
  syntax_check                                  430f98331f26401a732cf98095d1bfb1fd28dc987381cdb671966e1a201572fc
  run_solution                                  f63d9ecfc7e722a794130058152cf61ead19613c9149895997433fa55146fd26
  evaluate_variant                              0472e9c8e8af0db84f4b1d5d3f3a286b55aa84f3779ec68b1ae4a98630f649a0
"""

import ast
import re
import os
import subprocess
PROG_PY = os.environ.get("PROG_PYTHON", "<SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python")
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}
import textwrap
from pathlib import Path


def safe_read(path: Path) -> str:
    try:
        return Path(path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return Path(path).read_text(encoding="latin-1", errors="replace")

def normalize_output(text: str) -> str:
    if text is None:
        return ""
    return "\n".join(line.rstrip() for line in str(text).strip().splitlines()).strip()

def remove_ansi_and_control(text: str) -> str:
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", text)
    text = "".join(ch for ch in text if ch == "\n" or ch == "\t" or ord(ch) >= 32)
    return text

def extract_code_from_completion(text: str) -> str:
    """
    Extract code while preserving leading indentation inside fenced code.

    Important:
    Do NOT use .strip() on the captured code block, because that removes
    indentation from the first generated line. That broke cases where Qwen
    correctly returned fragments beginning with indented elif/else/if blocks.
    """
    text = remove_ansi_and_control(text or "")
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip("\n\r")

    # Prefer fenced code if model returns markdown.
    fence_match = re.search(
        r"```(?:python|py)?[ \t]*\n?(.*?)\n?[ \t]*```",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if fence_match:
        # Preserve spaces; only remove outer newlines.
        text = fence_match.group(1).strip("\n\r")
    else:
        text = text.replace("```python", "").replace("```py", "").replace("```", "").strip("\n\r")

    lines = text.splitlines()

    drop_prefixes = (
        "here is",
        "the missing",
        "missing code",
        "python code",
        "solution:",
        "answer:",
        "explanation:",
        "this code",
        "replace [mask]",
    )

    cleaned = []
    started = False
    for line in lines:
        low = line.strip().lower()

        if not started and any(low.startswith(p) for p in drop_prefixes):
            continue

        if low in {"", "python"} and not started:
            continue

        started = True

        if started and low.startswith(("explanation:", "note:", "because ")):
            break

        cleaned.append(line.rstrip())

    return "\n".join(cleaned).strip("\n\r")

def mask_line_indent(masked_code: str):
    lines = masked_code.splitlines()
    mask_lines = [i for i, line in enumerate(lines) if "[MASK]" in line]

    if len(mask_lines) != 1:
        raise ValueError(f"Expected exactly one [MASK], found {len(mask_lines)}")

    idx = mask_lines[0]
    line = lines[idx]
    indent = line[: len(line) - len(line.lstrip(" "))]
    return idx, indent

def prefix_with_indent(code: str, indent: str) -> str:
    out = []
    for line in code.splitlines():
        if line.strip():
            out.append(indent + line)
        else:
            out.append("")
    return "\n".join(out)

def smart_reindent_mixed_first_line(code: str, mask_indent: str) -> str:
    """
    Handles common LLM behavior:
    - first line starts at column 0
    - later lines are already indented, sometimes too much
    Then aligns the whole fragment under the [MASK] indentation.
    """
    code = code.replace("\t", "    ").strip("\n")
    if not code.strip():
        return code

    raw_lines = code.splitlines()

    # Trim leading/trailing blank lines.
    while raw_lines and not raw_lines[0].strip():
        raw_lines.pop(0)
    while raw_lines and not raw_lines[-1].strip():
        raw_lines.pop()

    if not raw_lines:
        return ""

    indents = []
    for line in raw_lines:
        if line.strip():
            indents.append(len(line) - len(line.lstrip(" ")))

    if not indents:
        return ""

    first_indent = len(raw_lines[0]) - len(raw_lines[0].lstrip(" "))
    positive_indents = [x for x in indents[1:] if x > 0]

    # If first line is column 0, preserve block structure, but reduce over-indented children.
    if first_indent == 0:
        subtract = 0
        if positive_indents:
            min_pos = min(positive_indents)
            if min_pos > 4:
                subtract = min_pos - 4

        adjusted = []
        for line in raw_lines:
            if not line.strip():
                adjusted.append("")
                continue

            cur = len(line) - len(line.lstrip(" "))
            new_cur = max(0, cur - subtract)
            adjusted.append(" " * new_cur + line.lstrip(" "))

        return prefix_with_indent("\n".join(adjusted), mask_indent)

    # Otherwise normal dedent + mask indent.
    return prefix_with_indent(textwrap.dedent("\n".join(raw_lines)).strip("\n"), mask_indent)

def replace_mask_line(masked_code: str, fragment: str) -> str:
    lines = masked_code.splitlines()
    idx, _ = mask_line_indent(masked_code)
    frag_lines = fragment.splitlines()

    new_lines = lines[:idx] + frag_lines + lines[idx + 1 :]
    return "\n".join(new_lines) + "\n"

def rebase_first_indent_to_mask_indent(code: str, mask_indent: str) -> str:
    """
    Rebase a fragment whose first nonblank line already has indentation.
    This handles model outputs that are already indented to the original code level.
    """
    code = code.replace("\t", "    ").strip("\n")
    lines = code.splitlines()

    nonblank = [line for line in lines if line.strip()]
    if not nonblank:
        return ""

    first_indent_n = len(nonblank[0]) - len(nonblank[0].lstrip(" "))

    adjusted = []
    for line in lines:
        if not line.strip():
            adjusted.append("")
            continue

        cur = len(line) - len(line.lstrip(" "))
        new_cur = max(0, cur - first_indent_n)
        adjusted.append(mask_indent + (" " * new_cur) + line.lstrip(" "))

    return "\n".join(adjusted)

def first_indent_level_to_mask_preserve_rest(code: str, mask_indent: str) -> str:
    """
    Fix GPT-style fragments where the first/top-level line lost indentation,
    but later lines already keep the correct relative indentation.

    Example:
    if cond:
            return 1
        elif other:
            return -1

    should become:
        if cond:
            return 1
        elif other:
            return -1
    """
    code = code.replace("\t", "    ").strip("\n")
    lines = code.splitlines()

    nonblank_indices = [i for i, line in enumerate(lines) if line.strip()]
    if not nonblank_indices:
        return ""

    first_idx = nonblank_indices[0]
    first_indent_n = len(lines[first_idx]) - len(lines[first_idx].lstrip(" "))
    mask_n = len(mask_indent)

    # If the first indentation level is already >= mask indent, leave it.
    if first_indent_n >= mask_n:
        return code

    delta = mask_n - first_indent_n
    adjusted = []

    for line in lines:
        if not line.strip():
            adjusted.append("")
            continue

        cur = len(line) - len(line.lstrip(" "))

        # Only shift lines at the same indentation level as the first line.
        # Preserve deeper lines because they are often already correctly aligned.
        if cur == first_indent_n:
            adjusted.append(" " * (cur + delta) + line.lstrip(" "))
        else:
            adjusted.append(line)

    return "\n".join(adjusted)

def make_variants(raw_completion: str, masked_code: str):
    base = extract_code_from_completion(raw_completion)
    _, indent = mask_line_indent(masked_code)

    variants = []
    seen = set()

    def add(name, code):
        if code is None:
            return
        code = code.strip("\n")
        key = code
        if code and key not in seen:
            seen.add(key)
            variants.append((name, code))

    # 1. Fix the common GPT case where only the first/top-level line lost indent.
    add("first_indent_level_to_mask_preserve_rest", first_indent_level_to_mask_preserve_rest(base, indent))

    # 2. Preserve model indentation exactly.
    add("raw_preserve_indent", base)

    # 3. Rebase the first nonblank line indentation to the mask indentation.
    add("rebase_first_indent_to_mask_indent", rebase_first_indent_to_mask_indent(base, indent))

    # 4. Smart mixed indentation variant from previous evaluators.
    smart = smart_reindent_mixed_first_line(base, indent)
    add("smart_mixed_indent_then_mask_indent", smart)

    # 4. Standard dedent then mask-indent.
    dedented = textwrap.dedent(base).strip("\n")
    add("dedent_then_mask_indent", prefix_with_indent(dedented, indent))

    # 5. Raw cleaned, kept for compatibility.
    add("raw_cleaned", base)

    # 6. Remove comment-only lines and re-indent.
    no_comment_lines = "\n".join(
        line for line in base.splitlines()
        if not line.strip().startswith("#")
    ).strip("\n")

    if no_comment_lines:
        add(
            "drop_comment_lines_then_mask_indent",
            prefix_with_indent(textwrap.dedent(no_comment_lines), indent),
        )

    return variants

def syntax_check(code: str):
    try:
        ast.parse(code)
        return True, ""
    except SyntaxError as e:
        return False, f"{e.__class__.__name__}: {e}"

def run_solution(solution_path: Path, stdin_text: str, timeout_seconds: int):
    try:
        result = subprocess.run(
            [PROG_PY, str(solution_path)],  # bench95 kit: benchmark interpreter + fixed hash seed (as the benchmark judge)
            input=stdin_text,
            text=True,
            capture_output=True,
            timeout=timeout_seconds,
            cwd=str(solution_path.parent),
            env=PROG_ENV,
        )
    except subprocess.TimeoutExpired:
        return None, "timeout"
    except Exception as e:
        return None, f"run_error:{type(e).__name__}:{e}"

    if result.returncode != 0:
        return result.stdout, f"nonzero_return:{result.returncode}:{result.stderr[-500:]}"

    return result.stdout, ""

CONSECUTIVE_TIMEOUT_STOP = 10  # per-model study: see patch_kit_early_stop.py


def evaluate_variant(solution_path: Path, tests, timeout_seconds: int):
    passed = 0
    details = []
    consecutive_timeouts = 0

    for i, t in enumerate(tests, 1):
        stdin_text = t.get("input", "")
        expected = t.get("expected_output", "")

        if consecutive_timeouts >= CONSECUTIVE_TIMEOUT_STOP:
            details.append({"test_index": i, "passed": False, "error": "timeout", "skipped": True,
                            "expected_normalized": normalize_output(expected), "got_normalized": ""})
            continue
        stdout, err = run_solution(solution_path, stdin_text, timeout_seconds)
        consecutive_timeouts = consecutive_timeouts + 1 if err == "timeout" else 0
        got_norm = normalize_output(stdout if stdout is not None else "")
        exp_norm = normalize_output(expected)

        ok = (not err) and (got_norm == exp_norm)

        if ok:
            passed += 1

        details.append({
            "test_index": i,
            "passed": ok,
            "error": err,
            "expected_normalized": exp_norm,
            "got_normalized": got_norm,
        })

    return passed, details
