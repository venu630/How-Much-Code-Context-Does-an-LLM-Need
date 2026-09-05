"""
Unified completion extraction for the final-454 baseline.

This module composes the two base extractors and the full union of the
reindentation transforms used by the four model-specific extractors, and
applies the same candidate set to every model.

Rationale. The four final-198 extractors differ in two independent ways: the
base extractor that recovers code from the raw response, and the set of
reindentation transforms applied to it. Holding the candidate set fixed across
models removes extraction as a confound in the model comparison.

Because the union is a superset of every model's original candidate set, and
the reported score is the maximum over candidates, no task can score lower
under this extractor than under its model-specific one.

Provenance. Every function used here is imported from the generated
model-specific modules, which were copied verbatim from the frozen final-198
screening scripts. No extraction logic is reimplemented:

  base extractors     52a (first fenced block), 53a (longest fence, prose scoring)
  transforms          52a (all seven)
  splice / syntax / execution   52a
"""

import importlib.util
import textwrap
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(
        "unified_src_" + name.replace(".", "_"), _HERE / name
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_FENCE = _load("52a_extract_gpt54mini_final454.py")   # gpt/glm/qwen base + all transforms
_PROSE = _load("53a_extract_claude46_final454.py")    # claude base

# Reused verbatim so the evaluation driver behaves identically.
safe_read = _FENCE.safe_read
normalize_output = _FENCE.normalize_output
mask_line_indent = _FENCE.mask_line_indent
prefix_with_indent = _FENCE.prefix_with_indent
replace_mask_line = _FENCE.replace_mask_line
syntax_check = _FENCE.syntax_check
run_solution = _FENCE.run_solution
evaluate_variant = _FENCE.evaluate_variant

BASE_EXTRACTORS = [
    ("fence", _FENCE.extract_code_from_completion),
    ("prose", _PROSE.extract_code_from_completion),
]


def make_variants(raw_completion, masked_code):
    """Union candidate set: every transform applied to every distinct base."""
    _, indent = mask_line_indent(masked_code)

    bases = []
    for base_name, extractor in BASE_EXTRACTORS:
        code = extractor(raw_completion)
        if code and code not in [b for _, b in bases]:
            bases.append((base_name, code))

    variants = []
    seen = set()

    def add(name, code):
        if code is None:
            return
        code = code.strip("\n")
        if code and code not in seen:
            seen.add(code)
            variants.append((name, code))

    for base_name, base in bases:
        add("%s:first_indent_level_to_mask_indent" % base_name,
            _FENCE.first_indent_level_to_mask_preserve_rest(base, indent))
        add("%s:raw_preserve_indent" % base_name, base)
        add("%s:rebase_first_indent_to_mask_indent" % base_name,
            _FENCE.rebase_first_indent_to_mask_indent(base, indent))
        add("%s:smart_mixed_indent_then_mask_indent" % base_name,
            _FENCE.smart_reindent_mixed_first_line(base, indent))
        add("%s:dedent_then_mask_indent" % base_name,
            prefix_with_indent(textwrap.dedent(base).strip("\n"), indent))

        no_comments = "\n".join(
            line for line in base.splitlines()
            if not line.strip().startswith("#")
        ).strip("\n")
        if no_comments:
            add("%s:drop_comment_lines_then_mask_indent" % base_name,
                prefix_with_indent(textwrap.dedent(no_comments), indent))

    return variants
