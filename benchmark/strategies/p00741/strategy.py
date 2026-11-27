# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(datasets):
    lines = []
    for grid in datasets:
        h = len(grid)
        w = len(grid[0])
        lines.append(f"{w} {h}")
        for row in grid:
            lines.append(" ".join(str(c) for c in row))
    lines.append("0 0")
    return "\n".join(lines) + "\n"


SAMPLE = """1 1
0
2 2
0 1
1 0
3 2
1 1 1
1 1 1
5 4
1 0 1 0 0
1 0 0 0 0
1 0 1 0 1
1 0 0 1 0
5 4
1 1 1 0 1
1 0 1 0 1
1 0 1 0 1
1 0 1 1 1
5 5
1 0 1 0 1
0 0 0 0 0
1 0 1 0 1
0 0 0 0 0
1 0 1 0 1
0 0
"""

EXAMPLES = [
    SAMPLE,
    _fmt([[[1]]]),
    _fmt([[[0]], [[1]]]),
    _fmt([[[1, 0, 1, 0, 1, 0, 1]]]),
    _fmt([[[1], [0], [1], [1], [0], [1]]]),
    _fmt([[[1] * 50 for _ in range(50)]]),
    _fmt([[[(i + j) % 2 for j in range(50)] for i in range(50)]]),
    _fmt([[[1 if (i % 2 == 0 and j % 2 == 0) else 0 for j in range(50)] for i in range(50)]]),
    _fmt([[[0] * 3 for _ in range(2)], [[1, 1], [1, 1]]]),
]


@st.composite
def _grid(draw, budget):
    mode = draw(st.sampled_from(["small", "line", "big"]))
    if mode == "small":
        w = draw(st.integers(1, 8))
        h = draw(st.integers(1, 8))
    elif mode == "line":
        if draw(st.booleans()):
            w, h = 1, draw(st.integers(1, 50))
        else:
            w, h = draw(st.integers(1, 50)), 1
    else:
        w = draw(st.integers(1, 50))
        h = draw(st.integers(1, 50))
    while w * h > budget:
        if w >= h:
            w = max(1, w // 2)
        else:
            h = max(1, h // 2)
    density = draw(st.sampled_from([0.0, 0.2, 0.4, 0.5, 0.7, 1.0, -1.0]))
    if density == -1.0:
        cells = draw(st.lists(st.integers(0, 1), min_size=w * h, max_size=w * h))
    else:
        thr = int(density * 100)
        vals = draw(st.lists(st.integers(0, 99), min_size=w * h, max_size=w * h))
        cells = [1 if v < thr else 0 for v in vals]
    return [cells[r * w:(r + 1) * w] for r in range(h)]


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 4))
    budget = 2500
    datasets = []
    for _ in range(n):
        if budget <= 0:
            break
        g = draw(_grid(budget))
        budget -= len(g) * len(g[0])
        datasets.append(g)
    return _fmt(datasets)


def inputs():
    return _inputs()
