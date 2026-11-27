import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(grid):
    H = len(grid)
    W = len(grid[0])
    lines = [f"{H} {W}"]
    for row in grid:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 3\n1 0 5\n2 2 3\n4 2 4\n",
    "6 6\n1 2 3 4 5 6\n8 6 9 1 2 0\n3 1 4 1 5 9\n2 6 5 3 5 8\n1 4 1 4 2 1\n2 7 1 8 2 8\n",
    "1 1\n100000\n",
    "1 1\n0\n",
    "2 2\n0 0\n0 0\n",
    "2 2\n100000 100000\n100000 100000\n",
    _fmt([[100000] * 100 for _ in range(2)]),
    _fmt([[(i * 7 + j * 13) % 100001 for j in range(2)] for i in range(100)]),
    _fmt([[100000 if (i + j) % 2 == 0 else 0 for j in range(20)] for i in range(20)]),
    _fmt([[(i * 31 + j * 17) % 10 for j in range(15)] for i in range(25)]),
]


@st.composite
def _grid_input(draw):
    if draw(st.integers(0, 15)) == 0:
        H, W = 1, 1
    else:
        H = draw(st.integers(2, 30))
        maxW = max(2, min(30, 900 // H))
        W = draw(st.integers(2, maxW))
    mode = draw(st.sampled_from(["small", "large", "zero", "mixed", "binary"]))
    if mode == "small":
        el = st.integers(0, 9)
    elif mode == "large":
        el = st.integers(90000, 100000)
    elif mode == "zero":
        el = st.just(0)
    elif mode == "binary":
        el = st.sampled_from([0, 100000])
    else:
        el = st.integers(0, 100000)
    grid = [draw(st.lists(el, min_size=W, max_size=W)) for _ in range(H)]
    return _fmt(grid)


def inputs():
    return _grid_input()
