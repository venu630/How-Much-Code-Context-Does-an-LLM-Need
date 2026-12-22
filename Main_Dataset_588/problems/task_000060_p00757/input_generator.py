import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(datasets):
    lines = []
    for h, w, s, grid in datasets:
        lines.append("%d %d %d" % (h, w, s))
        for row in grid:
            lines.append(" ".join(map(str, row)))
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


@st.composite
def _dataset(draw):
    h = draw(st.one_of(st.integers(2, 12), st.integers(1, 14)))
    w = draw(st.integers(1, 14))
    if h * w < 2:
        # need total >= 2 so that some s in [1, total-1] exists
        mode_vals = st.integers(2, 100)
    else:
        mode_vals = None
    vmode = draw(st.integers(0, 3))
    if vmode == 0:
        vals = st.integers(1, 100)
    elif vmode == 1:
        vals = st.integers(1, 3)
    elif vmode == 2:
        vals = st.just(draw(st.integers(1, 100)))
    else:
        vals = st.sampled_from([1, 2, 50, 100])
    if mode_vals is not None:
        vals = mode_vals
    grid = [[draw(vals) for _ in range(w)] for _ in range(h)]
    total = sum(sum(r) for r in grid)
    if total < 2:
        grid[0][0] = 2
        total = sum(sum(r) for r in grid)
    smode = draw(st.integers(0, 3))
    if smode == 0:
        s = draw(st.integers(1, total - 1))
    elif smode == 1:
        s = draw(st.integers(max(1, total - max(1, total // 4)), total - 1))
    elif smode == 2:
        s = draw(st.integers(1, max(1, min(total - 1, total // 3))))
    else:
        s = draw(st.sampled_from([1, total - 1, max(1, total // 2)]))
    s = max(1, min(s, total - 1))
    return (h, w, s, grid)


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(n)]
    return _fmt(ds)


def inputs():
    return _inputs()


EXAMPLES = [
    # first two sample datasets
    "3 3 33\n4 4 2\n2 9 6\n6 5 3\n3 4 15\n1 2 1 2\n2 1 2 1\n1 2 1 2\n0 0 0\n",
    # minimal: 1x2 (no horizontal split possible)
    "1 2 1\n1 1\n0 0 0\n",
    # minimal with horizontal split: 2x1
    "2 1 1\n1 1\n0 0 0\n",
    # tall column
    "32 1 50\n" + "\n".join(str((i % 7) + 1) for i in range(32)) + "\n0 0 0\n",
    # wide row
    "1 32 3199\n" + " ".join(["100"] * 32) + "\n0 0 0\n",
    # uniform 8x8, s = total-1
    "8 8 6399\n" + "\n".join(" ".join(["100"] * 8) for _ in range(8)) + "\n0 0 0\n",
    # 32x32 with small s (few qualifying rectangles)
    "32 32 5\n" + "\n".join(" ".join(str(((i * 3 + j * 5) % 9) + 1) for j in range(32)) for i in range(32)) + "\n0 0 0\n",
    # mixed 6x5 with mid s, multiple datasets
    "6 5 100\n" + "\n".join(" ".join(str(((i * 7 + j * 11) % 13) + 1) for j in range(5)) for i in range(6))
    + "\n4 4 30\n1 2 3 4\n4 3 2 1\n1 1 1 1\n9 9 9 9\n0 0 0\n",
]
