import math
import string
import itertools
from hypothesis import strategies as st


def _groups(n):
    if n == 1:
        return [[0]]
    return [[i] for i in range(n - 2)] + [[n - 2, n - 1]]


def _finest_max(grid, h, w):
    best = 0
    for rg in _groups(h):
        for cg in _groups(w):
            s = sum(int(grid[r][c]) for r in rg for c in cg)
            best = max(best, s)
    return best


def _fmt(h, w, k, grid):
    return "%d %d %d\n" % (h, w, k) + "\n".join(grid) + "\n"


EXAMPLES = [
    "3 5 4\n11100\n10001\n00111\n",
    "3 5 8\n11100\n10001\n00111\n",
    "4 10 4\n1110010010\n1000101110\n0011101001\n1101000111\n",
    "1 1 1\n0\n",
    "1 1 1\n1\n",
    "1 5 1\n10101\n",
    "5 1 1\n1\n0\n1\n0\n1\n",
    "4 6 4\n111111\n111111\n111111\n111111\n",
    "10 1000 1\n" + "\n".join(["0" * 1000] * 10) + "\n",
    "3 6 2\n101101\n011010\n110011\n",
]


@st.composite
def _zero_case(draw):
    h = draw(st.integers(1, 10))
    w = draw(st.integers(1, draw(st.sampled_from([5, 50, 1000]))))
    p = draw(st.sampled_from([0.0, 0.1, 0.5, 1.0]))
    grid = []
    for _ in range(h):
        row = draw(st.lists(st.booleans() if 0 < p < 1 else st.just(p == 1.0),
                            min_size=w, max_size=w))
        grid.append("".join("1" if b else "0" for b in row))
    total = sum(r.count("1") for r in grid)
    k = draw(st.integers(max(1, total), h * w)) if total <= h * w else h * w
    k = max(1, k)
    if total > k:
        k = h * w
    return _fmt(h, w, k, grid)


@st.composite
def _search_case(draw):
    h = draw(st.integers(1, 5))
    w = draw(st.integers(1, 9))
    dens = draw(st.sampled_from(["any", "dense", "sparse"]))
    if dens == "any":
        cell = st.sampled_from("01")
    elif dens == "dense":
        cell = st.sampled_from("0111")
    else:
        cell = st.sampled_from("0001")
    grid = []
    for _ in range(h):
        grid.append("".join(draw(st.lists(cell, min_size=w, max_size=w))))
    grid[-1] = grid[-1][:-1] + "1"
    fm = max(1, _finest_max(grid, h, w))
    total = sum(r.count("1") for r in grid)
    hi = max(fm, min(total, h * w))
    if draw(st.booleans()):
        k = draw(st.integers(fm, min(hi, fm + 1)))
    else:
        k = draw(st.integers(fm, hi))
    return _fmt(h, w, k, grid)


def inputs():
    return st.one_of(_search_case(), _search_case(), _search_case(), _zero_case())
