#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/test_ownership_regression_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/test_ownership_regression_v2.py (sha256 613502e0ec9d5c482563dabecab71f0330b76d558dee4a60d80822c0dd8bd59b) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/test_ownership_regression_v2.py (sha256 0d7b23b63d40107e) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 5 -- static ownership regression tests for the final-309 RQ1 ablation.

Every case is a hand-written source fixture.  Nothing here executes a benchmark
program, a test, an evaluator or a model: the fixtures are parsed and tokenised
statically and their character spans are inspected.

Covers the §13 edge cases plus the Option B carve-outs approved on 2026-08-12.
"""

import sys
import traceback

sys.path.insert(0, "<SERVER_ROOT>/ablation_dataset_bench_claude309/scripts")

from bench_claude309_ownership_v2 import (  # noqa: E402
    CATEGORY_NAME, compute_ownership, transform, pairwise_overlaps, intersect,
)

RESULTS = []


def check(name, condition, detail=""):
    RESULTS.append((name, bool(condition), detail))
    if not condition:
        print(f"  FAIL  {name}  {detail}")
    return bool(condition)


def owned_text(ownership, number):
    return [entry["text"] for entry in ownership[number]["spans"]]


def owns_exactly(ownership, number, expected):
    return sorted(owned_text(ownership, number)) == sorted(expected)


def analyse(source):
    _, ownership = compute_ownership(source)
    return ownership


def assert_disjoint(name, ownership):
    violations = pairwise_overlaps(ownership)
    detail = ""
    if violations:
        left, right, shared = violations[0]
        detail = (f"{left:02d}x{right:02d} shares {shared[:3]} "
                  f"(+{len(violations) - 1} more pairs)")
    return check(f"{name}: all 55 pairs disjoint", not violations, detail)


# --------------------------------------------------------------------------


def test_nested_io_in_return():
    """§13: `return input()` -- the I/O carve-out inside a control transfer."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def read():  # helper\n"
        "    if True:\n"
        "        return input()\n"
        "    while False:\n"
        "        [MASK]\n"
        "    x = 1\n"
    )
    own = analyse(source)
    check("return input(): 06 owns exactly input()",
          owns_exactly(own, 6, ["input()"]), owned_text(own, 6))
    check("return input(): 07 owns the keyword, not the call",
          "return" in owned_text(own, 7) and "input()" not in owned_text(own, 7),
          owned_text(own, 7))
    check("return input(): 06 and 07 do not intersect",
          not intersect(own[6]["owned_spans"], own[7]["owned_spans"]))
    assert_disjoint("return input()", own)


def test_ordinary_return_payload():
    """§13: `return value + 1` -- 07 owns the payload, 08 must not."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f(value):  # c\n"
        "    if value:\n"
        "        return value + 1\n"
        "    while value:\n"
        "        [MASK]\n"
        "    print(value)\n"
    )
    own = analyse(source)
    text07 = owned_text(own, 7)
    check("return value + 1: 07 owns return/value/+/1",
          {"return", "value", "+", "1"} <= set(text07), text07)
    check("return value + 1: 08 does not overlap the return payload",
          not intersect(own[7]["owned_spans"], own[8]["owned_spans"]))
    assert_disjoint("return value + 1", own)


def test_raise_payload():
    """§13: `raise ValueError("bad")` belongs to 07, not 08."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f(x):  # c\n"
        "    if x:\n"
        "        raise ValueError(\"bad\")\n"
        "    while x:\n"
        "        [MASK]\n"
        "    print(x)\n"
    )
    own = analyse(source)
    text07 = owned_text(own, 7)
    check("raise: 07 owns the raise payload",
          {"raise", "ValueError", "(", "bad", ")"} & set(text07) or
          any("ValueError" in t for t in text07), text07)
    check("raise: string literal is not claimed by 11",
          not any('"' in t for t in owned_text(own, 11)))
    assert_disjoint("raise ValueError", own)


def test_io_inside_assignment():
    """§13: `x = int(input())` -- 06 keeps the call, 08 keeps the residue."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f():  # c\n"
        "    if True:\n"
        "        x = int(input())\n"
        "    while False:\n"
        "        [MASK]\n"
        "    return x\n"
    )
    own = analyse(source)
    check("x = int(input()): 06 owns exactly input()",
          owns_exactly(own, 6, ["input()"]), owned_text(own, 6))
    check("x = int(input()): 08 owns the assignment residue but not input()",
          "input()" not in owned_text(own, 8) and "x" in owned_text(own, 8),
          owned_text(own, 8))
    check("x = int(input()): 06 and 08 do not intersect",
          not intersect(own[6]["owned_spans"], own[8]["owned_spans"]))
    assert_disjoint("x = int(input())", own)


def test_inline_comment():
    """§13: `x = 10  # result` -- 09 owns only the comment token."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f():\n"
        "    if True:\n"
        "        x = 10  # result\n"
        "    while False:\n"
        "        [MASK]\n"
        "    print(x)\n"
    )
    own = analyse(source)
    check("inline comment: 09 owns exactly '# result'",
          owns_exactly(own, 9, ["# result"]), owned_text(own, 9))
    out = transform(source, own, 9)
    check("inline comment: statement and newline survive removal",
          "        x = 10" in out and out.count("\n") == source.count("\n"),
          repr(out.splitlines()[6]))
    assert_disjoint("inline comment", own)


def test_full_line_comment():
    """§13: a standalone comment owns its entire physical line."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f():\n"
        "    if True:\n"
        "        # calculate result\n"
        "        x = 10\n"
        "    while False:\n"
        "        [MASK]\n"
        "    print(x)\n"
    )
    own = analyse(source)
    check("full-line comment: 09 owns indentation + text + newline",
          "        # calculate result\n" in owned_text(own, 9), owned_text(own, 9))
    out = transform(source, own, 9)
    check("full-line comment: no whitespace-only residue line",
          "        \n" not in out and "# calculate" not in out)
    check("full-line comment: one line fewer",
          len(out.splitlines()) == len(source.splitlines()) - 1)
    assert_disjoint("full-line comment", own)


def test_blank_line_freezing():
    """§10.10 / §26: only baseline blank lines belong to 10."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f():\n"
        "    # a comment line\n"
        "    if True:\n"
        "        x = 1\n"
        "    while False:\n"
        "        [MASK]\n"
        "    print(x)\n"
    )
    own = analyse(source)
    check("blank lines: 10 owns exactly the two baseline blanks",
          own[10]["owned_span_count"] == 2, own[10]["owned_span_count"])
    check("blank lines: 10 does not own the comment line",
          not any("#" in t for t in owned_text(own, 10)))
    after09 = transform(source, own, 9)
    own_after = analyse(after09)
    check("blank lines: removing 09 does not create new category-10 members",
          own_after[10]["owned_span_count"] == 2,
          f"before=2 after={own_after[10]['owned_span_count']}")
    assert_disjoint("blank lines", own)


def test_whitespace_conservatism():
    """§10.11: 11 must not touch strings, comments, indentation, blanks or [MASK]."""
    source = (
        "import sys\n"
        "MOD  =  7\n"
        "\n"
        "\n"
        "def f():\n"
        "    s = 'a  b'   # keep  me\n"
        "    if MOD  >  1:\n"
        "        y  =  2\n"
        "    while False:\n"
        "        [MASK]\n"
        "    return s\n"
    )
    own = analyse(source)
    ws = owned_text(own, 11)
    check("whitespace: only space/tab/formfeed is owned",
          all(all(c in " \t\f" for c in t) for t in ws), ws)
    check("whitespace: string interior untouched",
          not intersect(own[11]["owned_spans"],
                        [(source.index("'a  b'"), source.index("'a  b'") + 6)]))
    check("whitespace: comment interior untouched",
          not intersect(own[11]["owned_spans"],
                        [(source.index("# keep  me"), source.index("# keep  me") + 10)]))
    check("whitespace: [MASK] untouched",
          not intersect(own[11]["owned_spans"],
                        [(source.index("[MASK]"), source.index("[MASK]") + 6)]))
    out = transform(source, own, 11)
    check("whitespace: indentation preserved", "    return s" in out and "        [MASK]" in out)
    check("whitespace: line count unchanged",
          len(out.splitlines()) == len(source.splitlines()))
    check("whitespace: [MASK] still present exactly once", out.count("[MASK]") == 1)
    assert_disjoint("whitespace conservatism", own)


def test_option_b_whitespace_yields_to_headers():
    """Option B: 11 must not claim whitespace on a line owned by 01-05."""
    source = (
        "import  sys\n"
        "MOD  =  7\n"
        "\n"
        "\n"
        "def  f(a):\n"
        "    if  a  >  1:\n"
        "        x = 1\n"
        "    while  a:\n"
        "        [MASK]\n"
        "    return x\n"
    )
    own = analyse(source)
    for number in (1, 2, 3, 4, 5):
        check(f"Option B: 11 disjoint from {number:02d}",
              not intersect(own[11]["owned_spans"], own[number]["owned_spans"]))
    surrendered = sum(len(c) for n, c in
                      [(11, own[11]["option_b_carveouts"])])
    check("Option B: category 11 recorded its surrendered spans", surrendered > 0, surrendered)
    assert_disjoint("Option B whitespace", own)


def test_option_b_io_beats_global():
    """Option B: `input()` inside a module-level assignment belongs to 06, not 02."""
    source = (
        "import sys\n"
        "n, x = list(map(int, input().split()))\n"
        "\n"
        "\n"
        "def f():\n"
        "    if n:\n"
        "        print(x)\n"
        "    while n:\n"
        "        [MASK]\n"
        "    return n\n"
    )
    own = analyse(source)
    check("Option B: 06 owns input() at module scope",
          any("input()" == t for t in owned_text(own, 6)), owned_text(own, 6))
    check("Option B: 02 does not own input()",
          not any("input()" in t for t in owned_text(own, 2)), owned_text(own, 2))
    check("Option B: 02 and 06 do not intersect",
          not intersect(own[2]["owned_spans"], own[6]["owned_spans"]))
    check("Option B: the 02->06 carve-out is recorded",
          any(c["winning_category"] == "06" for c in own[2]["option_b_carveouts"]),
          own[2]["option_b_carveouts"])
    out = transform(source, own, 2)
    check("Option B: input() survives the category-02 ablation", "input()" in out)
    assert_disjoint("Option B io-over-global", own)


def test_module_vs_local_assignment():
    """§10.02: module-scope assignments are 02; function-scope ones are 08."""
    source = (
        "import sys\n"
        "MOD = 1000000007\n"
        "\n"
        "\n"
        "def f():  # c\n"
        "    local = 5\n"
        "    if MOD:\n"
        "        local += 1\n"
        "    while MOD:\n"
        "        [MASK]\n"
        "    return local\n"
    )
    own = analyse(source)
    check("02 owns the module-level assignment",
          any("MOD" in t for t in owned_text(own, 2)), owned_text(own, 2))
    check("08 owns the local assignments",
          any("local" in t for t in owned_text(own, 8)))
    check("08 does not own the module-level assignment",
          not intersect(own[8]["owned_spans"], own[2]["owned_spans"]))
    assert_disjoint("module vs local assignment", own)


def test_multiline_signature_and_headers():
    """§13: multiline signature / conditional / loop headers."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def solve(\n"
        "    a,\n"
        "    b,\n"
        "):  # sig\n"
        "    if (a\n"
        "            and b):\n"
        "        print(a)\n"
        "    for i in range(\n"
        "        a,\n"
        "    ):\n"
        "        [MASK]\n"
        "    return b\n"
    )
    own = analyse(source)
    check("multiline signature: 03 owns a multiline header",
          any(entry.get("multiline") for entry in own[3]["spans"]),
          [e["text"][:20] for e in own[3]["spans"]])
    check("multiline conditional: 04 owns a multiline header",
          any(entry.get("multiline") for entry in own[4]["spans"]))
    check("multiline loop: 05 owns a multiline header",
          any(entry.get("multiline") for entry in own[5]["spans"]))
    out = transform(source, own, 3)
    check("multiline signature: body survives", "        print(a)" in out)
    check("multiline signature: [MASK] survives", out.count("[MASK]") == 1)
    assert_disjoint("multiline headers", own)


def test_else_and_elif():
    """04 owns if / elif / else headers; 05 owns loop else."""
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def f(a):  # c\n"
        "    if a > 2:\n"
        "        print(1)\n"
        "    elif a > 1:\n"
        "        print(2)\n"
        "    else:\n"
        "        print(3)\n"
        "    while a:\n"
        "        [MASK]\n"
        "    else:\n"
        "        print(4)\n"
        "    return a\n"
    )
    own = analyse(source)
    kinds = {entry["construct"] for entry in own[4]["spans"]}
    check("04 covers if / elif / else", {"if", "elif", "else"} <= kinds, kinds)
    loop_kinds = {entry["construct"] for entry in own[5]["spans"]}
    check("05 covers the loop and its else", "loop_else" in loop_kinds, loop_kinds)
    assert_disjoint("else and elif", own)


def test_post_colon_whitespace_yields_to_headers():
    """v2 regression: whitespace after a header colon is destroyed by the

    whole-line deletion of categories 03/04/05, so category 11 must not own it.
    Under v1 this let 13 of 616 variants (56-task build) destroy another category's owned text.
    Covers all three shapes seen in the real data.
    """
    source = (
        "import sys\n"
        "MOD = 7\n"
        "\n"
        "\n"
        "def Yes(): print('Yes')\n"          # one-line body after the colon
        "def f(a):\n"
        "    if a == 3:           # note\n"  # retained comment after the colon
        "        b = 1\n"
        "    while(a) : \n"                  # trailing whitespace after the colon
        "        [MASK]\n"
        "    return b\n"
    )
    own = analyse(source)

    for number in (3, 4, 5):
        destroyed = own[number]["destroyed_spans"]
        clash = intersect(destroyed, own[11]["owned_spans"])
        check(f"post-colon: category {number:02d} destroys nothing owned by 11",
              not clash,
              [(s, e, source[s:e]) for s, e in clash[:4]])

    # the three specific characters must be surrendered, not owned by 11
    for probe in ("def Yes():", "if a == 3:", "while(a) :"):
        after = source.index(probe) + len(probe)
        check(f"post-colon: 11 does not own whitespace after {probe!r}",
              not intersect(own[11]["owned_spans"], [(after, after + 1)]))

    # and the transformations still preserve what they are supposed to
    out3 = transform(source, own, 3)
    check("post-colon: one-line body survives the signature ablation",
          "print('Yes')" in out3, out3.splitlines()[:6])
    out4 = transform(source, own, 4)
    check("post-colon: retained comment survives the conditional ablation",
          "# note" in out4)
    assert_disjoint("post-colon whitespace", own)


def test_mask_is_never_owned():
    """§11: no category may own any character of the [MASK] placeholder."""
    source = (
        "import sys  # i\n"
        "MOD  =  7\n"
        "\n"
        "\n"
        "def f(a):\n"
        "    # note\n"
        "    if a:\n"
        "        x = int(input())\n"
        "    while a:\n"
        "        [MASK]\n"
        "    raise ValueError('x')\n"
    )
    own = analyse(source)
    start = source.index("[MASK]")
    mask = [(start, start + 6)]
    ok = True
    for number in sorted(own):
        if intersect(own[number]["owned_spans"], mask):
            ok = False
            check(f"[MASK] not owned by {number:02d}", False)
    check("[MASK] is owned by no category", ok)
    for number in sorted(own):
        out = transform(source, own, number)
        if not check(f"[MASK] survives category {number:02d} exactly once",
                     out.count("[MASK]") == 1, repr(out)):
            break
    assert_disjoint("mask protection", own)


def test_all_eleven_produce_independent_variants():
    """§9: every variant derives from the same baseline, never cumulatively."""
    source = (
        "import sys  # i\n"
        "MOD  =  7\n"
        "\n"
        "\n"
        "def f(a):  # sig\n"
        "    # note\n"
        "    if a  >  1:\n"
        "        x = int(input())\n"
        "        print(x)\n"
        "    while a:\n"
        "        [MASK]\n"
        "    return a + 1\n"
    )
    own = analyse(source)
    outputs = {number: transform(source, own, number) for number in sorted(own)}
    check("all 11 variants generated", len(outputs) == 11)
    check("every variant differs from the baseline",
          all(out != source for out in outputs.values()),
          [n for n, o in outputs.items() if o == source])
    check("every variant is distinct", len(set(outputs.values())) == 11,
          f"{len(set(outputs.values()))} distinct")
    check("every variant keeps exactly one [MASK]",
          all(out.count("[MASK]") == 1 for out in outputs.values()))
    for number in sorted(own):
        check(f"category {number:02d} reports at least one owned span",
              own[number]["owned_span_count"] > 0,
              f"owned_span_count={own[number]['owned_span_count']}")
    assert_disjoint("eleven independent variants", own)


TESTS = [
    test_nested_io_in_return,
    test_ordinary_return_payload,
    test_raise_payload,
    test_io_inside_assignment,
    test_inline_comment,
    test_full_line_comment,
    test_blank_line_freezing,
    test_whitespace_conservatism,
    test_option_b_whitespace_yields_to_headers,
    test_option_b_io_beats_global,
    test_module_vs_local_assignment,
    test_multiline_signature_and_headers,
    test_else_and_elif,
    test_post_colon_whitespace_yields_to_headers,
    test_mask_is_never_owned,
    test_all_eleven_produce_independent_variants,
]


def main():
    errors = []
    for test in TESTS:
        print(f"[{test.__name__}]")
        try:
            test()
        except Exception:
            errors.append((test.__name__, traceback.format_exc()))
            print(f"  ERROR {test.__name__}")
            print(traceback.format_exc())

    passed = sum(1 for _, ok, _ in RESULTS if ok)
    failed = len(RESULTS) - passed
    print()
    print("=" * 70)
    print(f"fixtures        : {len(TESTS)}")
    print(f"assertions      : {len(RESULTS)}")
    print(f"assertions pass : {passed}")
    print(f"assertions fail : {failed}")
    print(f"errored fixtures: {len(errors)}")
    print("models executed: False | task programs executed: False | "
          "tests executed: False | evaluators executed: False")
    print("RESULT:", "PASS" if failed == 0 and not errors else "FAIL")
    print("=" * 70)
    return 0 if failed == 0 and not errors else 1


if __name__ == "__main__":
    sys.exit(main())
