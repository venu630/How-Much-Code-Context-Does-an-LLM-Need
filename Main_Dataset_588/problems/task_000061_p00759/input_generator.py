import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(h, w, grid_lines):
    # grid_lines: list of 2h-1 lists of ints
    out = ["%d %d" % (h, w)]
    for idx, row in enumerate(grid_lines):
        s = " ".join(str(x) for x in row)
        if idx % 2 == 0:
            out.append(" " + s)
        else:
            out.append(s)
    return "\n".join(out)


def _uniform(h, w, v):
    lines = []
    for i in range(2 * h - 1):
        if i % 2 == 0:
            lines.append([v] * (w - 1))
        else:
            lines.append([v] * w)
    return lines


SAMPLE = """4 8
 0 0 0 0 0 0 1
0 0 0 0 0 0 0 1
 0 0 0 0 1 0 0
0 1 1 1 1 0 0 0
 1 0 0 0 0 0 0
0 0 0 0 0 0 0 0
 0 0 0 0 0 1 0
4 8
 0 0 0 0 0 0 1
0 0 0 0 0 0 0 1
 0 0 0 0 1 0 0
0 1 1 1 1 0 0 0
 1 0 0 0 0 0 0
0 0 0 0 0 0 0 0
 0 0 0 0 0 0 1
2 2
 0
0 0
 0
3 3
 0 0
0 1 0
 0 1
0 0 0
 0 0
2 4
 1 0 1
0 0 0 0
 0 1 0
0 0
"""


def _one_door():
    lines = _uniform(2, 2, 1)
    lines[0][0] = 0
    return _fmt(2, 2, lines) + "\n0 0\n"


def _single_path():
    # 3x3 with only right-edge/bottom path open
    lines = _uniform(3, 3, 1)
    lines[0] = [0, 0]
    lines[1] = [1, 1, 0]
    lines[3] = [1, 1, 0]
    return _fmt(3, 3, lines) + "\n0 0\n"


EXAMPLES = [
    SAMPLE,
    _fmt(2, 2, _uniform(2, 2, 0)) + "\n0 0\n",
    _one_door(),
    _single_path(),
    _fmt(30, 2, _uniform(30, 2, 0)) + "\n0 0\n",
    _fmt(2, 30, _uniform(2, 30, 0)) + "\n0 0\n",
    _fmt(12, 12, _uniform(12, 12, 0)) + "\n" + _fmt(3, 4, _uniform(3, 4, 0)) + "\n0 0\n",
]


@st.composite
def _dataset(draw):
    h = draw(st.integers(2, 10))
    w = draw(st.integers(2, 10))
    mode = draw(st.sampled_from(["dense", "sparse", "mixed", "all0"]))
    if mode == "all0":
        lines = _uniform(h, w, 0)
    else:
        if mode == "dense":
            bit = st.sampled_from([0, 0, 0, 0, 1])
        elif mode == "sparse":
            bit = st.sampled_from([0, 1, 1])
        else:
            bit = st.integers(0, 1)
        lines = []
        for i in range(2 * h - 1):
            n = w - 1 if i % 2 == 0 else w
            lines.append(draw(st.lists(bit, min_size=n, max_size=n)))
    # ensure at least one door exists (program needs ds nonempty)
    if not any(x == 0 for row in lines for x in row):
        lines[0][0] = 0
    return _fmt(h, w, lines)


@st.composite
def _all(draw):
    k = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(k)]
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _all()
