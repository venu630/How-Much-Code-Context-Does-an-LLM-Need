import math
import string
import itertools
from hypothesis import strategies as st


def fmt(v):
    return "%d.%03d" % (v // 1000, v % 1000)


SAMPLE = """3
10.000 10.000 50.000 10.000
40.000 10.000 50.000 10.000
40.000 40.000 50.000 10.000
2
30.000 30.000 30.000 20.000
40.000 40.000 40.000 20.000
5
5.729 15.143 3.996 25.837
6.013 14.372 4.818 10.671
80.115 63.292 84.477 15.120
64.095 80.924 70.029 14.881
39.472 85.116 71.369 5.553
0
"""


def _build(datasets):
    lines = []
    for cells in datasets:
        lines.append(str(len(cells)))
        for (x, y, z, r) in cells:
            lines.append(" ".join(fmt(v) for v in (x, y, z, r)))
    lines.append("0")
    return "\n".join(lines) + "\n"


def _grid_example():
    cells = []
    for i in range(100):
        x = 1000 + (i % 10) * 9000
        y = 1000 + (i // 10) * 9000
        z = 50000 + ((i * 37) % 11) * 1000
        r = 1 + (i * 131) % 4000
        cells.append((x, y, z, r))
    return cells


EXAMPLES = [
    SAMPLE,
    # single cell
    _build([[(50000, 50000, 50000, 1000)]]),
    # touching exactly
    _build([[(10000, 10000, 10000, 10000), (30000, 10000, 10000, 10000)]]),
    # enclosing
    _build([[(50000, 50000, 50000, 99999), (50000, 50000, 50000, 1), (60000, 40000, 50000, 5000)]]),
    # far apart tiny spheres at corners
    _build([[(1, 1, 1, 1), (99999, 99999, 99999, 1), (1, 99999, 1, 1), (99999, 1, 99999, 1)]]),
    # many cells
    _build([_grid_example()]),
    # multiple datasets mixed
    _build([
        [(1, 1, 1, 1)],
        [(10000, 10000, 10000, 1000), (12000, 10000, 10000, 1000), (90000, 90000, 90000, 500)],
        [(50000, 50000, 50000, 30000), (60000, 60000, 60000, 30000)],
    ]),
]


@st.composite
def _cell(draw, rmode):
    coord = st.integers(min_value=1, max_value=99999)
    x = draw(coord)
    y = draw(coord)
    z = draw(coord)
    if rmode == 0:
        r = draw(st.integers(min_value=1, max_value=5000))
    elif rmode == 1:
        r = draw(st.integers(min_value=1, max_value=99999))
    else:
        r = draw(st.integers(min_value=10000, max_value=40000))
    return (x, y, z, r)


@st.composite
def _clustered(draw, n):
    # cells near a few centers so that overlaps occur
    k = draw(st.integers(min_value=1, max_value=4))
    centers = [
        (draw(st.integers(10000, 90000)), draw(st.integers(10000, 90000)), draw(st.integers(10000, 90000)))
        for _ in range(k)
    ]
    cells = []
    for i in range(n):
        cx, cy, cz = centers[draw(st.integers(0, k - 1))]
        d = st.integers(-8000, 8000)
        x = min(99999, max(1, cx + draw(d)))
        y = min(99999, max(1, cy + draw(d)))
        z = min(99999, max(1, cz + draw(d)))
        r = draw(st.integers(1, 8000))
        cells.append((x, y, z, r))
    return cells


@st.composite
def _dataset(draw, maxn):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, min(30, maxn)), st.integers(1, maxn)))
    mode = draw(st.integers(0, 3))
    if mode == 3:
        return draw(_clustered(n))
    return [draw(_cell(mode)) for _ in range(n)]


@st.composite
def _input(draw):
    nd = draw(st.integers(min_value=1, max_value=4))
    datasets = []
    budget = 200
    for _ in range(nd):
        if budget <= 0:
            break
        ds = draw(_dataset(min(100, budget)))
        budget -= len(ds)
        datasets.append(ds)
    return _build(datasets)


def inputs():
    return _input()
