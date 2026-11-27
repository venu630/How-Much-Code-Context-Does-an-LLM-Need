import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """3 2 3
0 1 10
1 2 10
0 0
1 10
2 0
3 2 4
0 1 10
1 2 10
0 0
1 10
2 20
0 40
10 10 10
0 1 39
2 3 48
3 5 20
4 8 43
3 9 10
8 9 40
3 4 5
5 7 20
1 7 93
1 3 20
0 0
1 100000000
2 100
3 543
4 500
5 400
6 300
7 200
8 100
9 100
0 0 0
"""


def _ex_chain():
    # n=100 path graph, L=100 requests along path at increasing times
    lines = ["100 99 100"]
    for i in range(99):
        lines.append(f"{i} {i+1} 1")
    for i in range(100):
        lines.append(f"{i} {i}")
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


def _ex_same_house():
    lines = ["1 0 50"]
    for i in range(50):
        lines.append(f"0 {i * 2}")
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


def _ex_disconnected():
    lines = ["5 1 6", "0 1 100"]
    reqs = [(0, 0), (1, 100), (2, 0), (3, 0), (4, 5), (2, 100000000)]
    for p, t in reqs:
        lines.append(f"{p} {t}")
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


def _ex_same_time():
    lines = ["4 3 4", "0 1 1", "1 2 1", "2 3 1"]
    for p in range(4):
        lines.append(f"{p} 0")
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    "1 0 1\n0 0\n0 0 0\n",
    "1 0 1\n0 100000000\n0 0 0\n",
    _ex_chain(),
    _ex_same_house(),
    _ex_disconnected(),
    _ex_same_time(),
    "2 1 2\n0 1 100\n0 0\n1 99\n2 1 2\n0 1 100\n0 0\n1 100\n0 0 0\n",
]


@st.composite
def _dataset(draw):
    big = draw(st.integers(0, 9)) == 0
    n = draw(st.integers(1, 100)) if big else draw(st.integers(1, 12))
    pairs_all = n * (n - 1) // 2
    m_cap = min(pairs_all, 60)
    m = draw(st.integers(0, m_cap)) if m_cap > 0 else 0
    edges = []
    if m > 0:
        if pairs_all <= 200:
            allp = [(u, v) for u in range(n) for v in range(u + 1, n)]
            idxs = draw(st.lists(st.integers(0, len(allp) - 1), min_size=m, max_size=m, unique=True))
            chosen = [allp[i] for i in idxs]
        else:
            chosen = draw(st.lists(
                st.tuples(st.integers(0, n - 1), st.integers(0, n - 1))
                .filter(lambda x: x[0] < x[1]),
                min_size=m, max_size=m, unique=True))
        maxd = draw(st.sampled_from([1, 10, 100]))
        for u, v in chosen:
            edges.append((u, v, draw(st.integers(1, maxd))))
    l = draw(st.integers(1, 40))
    tmode = draw(st.integers(0, 2))
    if tmode == 0:
        tmax = 50
    elif tmode == 1:
        tmax = 500
    else:
        tmax = 10 ** 8
    tstrat = st.one_of(st.integers(0, tmax), st.sampled_from([0, tmax]))
    reqs = draw(st.lists(st.tuples(st.integers(0, n - 1), tstrat),
                         min_size=1, max_size=l, unique=True))
    lines = [f"{n} {len(edges)} {len(reqs)}"]
    for u, v, d in edges:
        lines.append(f"{u} {v} {d}")
    for p, t in reqs:
        lines.append(f"{p} {t}")
    return lines


@st.composite
def _input(draw):
    k = draw(st.integers(1, 3))
    lines = []
    for _ in range(k):
        lines.extend(draw(_dataset()))
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
