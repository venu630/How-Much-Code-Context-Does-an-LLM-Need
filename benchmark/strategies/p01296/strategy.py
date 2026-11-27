import math
import string
import itertools
from hypothesis import strategies as st

MAXC = 10**9 - 1


def _fmt(datasets):
    out = []
    for fs in datasets:
        out.append(str(len(fs)))
        for x, y, d in fs:
            out.append("%d %d %s" % (x, y, d))
    out.append("0")
    return "\n".join(out) + "\n"


def _rows_example():
    fs = []
    for j in range(10):
        for i in range(20):
            fs.append((2 * i, j, 'x'))
    return _fmt([fs])


def _cols_mixed_example():
    fs = []
    for i in range(10):
        for j in range(10):
            if (i + j) % 2 == 0:
                fs.append((3 * i, 3 * j, 'x'))
            else:
                fs.append((3 * i, 3 * j, 'y'))
    return _fmt([fs])


EXAMPLES = [
    "4\n0 0 x\n2 0 x\n0 1 x\n2 1 x\n4\n1 0 x\n0 1 x\n2 1 x\n1 2 x\n4\n0 0 x\n2 0 y\n0 1 y\n1 2 x\n0\n",
    "1\n0 0 x\n0\n",
    "1\n999999999 999999999 y\n0\n",
    "3\n0 0 x\n2 0 x\n1 1 x\n0\n",
    "2\n0 0 x\n5 5 y\n1\n1000 1000 x\n0\n",
    _rows_example(),
    _cols_mixed_example(),
    "3\n0 0 y\n1 0 y\n2 0 y\n2\n0 0 x\n0 1 x\n0\n",
]


@st.composite
def _dataset(draw):
    W = draw(st.integers(min_value=1, max_value=20))
    H = draw(st.integers(min_value=1, max_value=20))
    attempts = draw(st.integers(min_value=1, max_value=200))
    occ = set()
    fs = []
    for _ in range(attempts):
        x = draw(st.integers(min_value=0, max_value=W))
        y = draw(st.integers(min_value=0, max_value=H))
        d = draw(st.sampled_from(['x', 'y']))
        c2 = (x + 1, y) if d == 'x' else (x, y + 1)
        if (x, y) in occ or c2 in occ:
            continue
        occ.add((x, y))
        occ.add(c2)
        fs.append((x, y, d))
        if len(fs) >= 200:
            break
    big = draw(st.booleans())
    if big:
        ox = draw(st.integers(min_value=0, max_value=MAXC - W - 1))
        oy = draw(st.integers(min_value=0, max_value=MAXC - H - 1))
    else:
        ox = 0
        oy = 0
    return [(x + ox, y + oy, d) for x, y, d in fs]


@st.composite
def _inputs(draw):
    k = draw(st.integers(min_value=1, max_value=3))
    ds = [draw(_dataset()) for _ in range(k)]
    return _fmt(ds)


def inputs():
    return _inputs()
