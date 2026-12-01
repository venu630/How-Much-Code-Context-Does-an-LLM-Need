import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(datasets):
    out = []
    for n, s, g, edges in datasets:
        out.append(f"{n} {len(edges)} {s} {g}")
        for x, y, lab in edges:
            out.append(f"{x} {y} {lab}")
    out.append("0 0 0 0")
    return "\n".join(out) + "\n"


SAMPLE = """4 7 0 2
0 1 abra
0 1 oil
2 0 ket
1 3 cada
3 3 da
3 2 bra
2 3 ket
2 2 0 1
0 0 a
0 1 b
5 6 3 0
3 1 op
3 2 op
3 4 opq
1 0 st
2 0 qr
4 0 r
2 1 0 1
1 1 loooop
0 0 0 0
"""


def _big_example():
    n = 40
    edges = []
    letters = "abcdefghijklmnopqrstuvwxyz"
    for i in range(200):
        x = (i * 7) % n
        y = (i * 13 + 5) % n
        L = 1 + (i % 6)
        lab = "".join(letters[(i * 3 + j * 5) % 26] for j in range(L))
        edges.append((x, y, lab))
    return _fmt([(n, 0, 39, edges)])


def _chain_example():
    n = 40
    edges = [(i, i + 1, "zzzzzz") for i in range(39)]
    edges.append((0, 0, "a"))
    edges.append((5, 5, "b"))
    return _fmt([(n, 0, 39, edges)])


EXAMPLES = [
    SAMPLE,
    "2 0 0 1\n0 0 0 0\n",
    "3 2 0 2\n0 1 abc\n2 1 x\n0 0 0 0\n",
    "2 2 0 1\n0 0 a\n0 1 b\n2 1 1 0\n1 0 z\n0 0 0 0\n",
    _chain_example(),
    _big_example(),
    "3 5 2 0\n2 1 ab\n2 1 ab\n1 0 c\n1 1 a\n2 0 abd\n3 3 0 1\n0 1 ab\n0 2 a\n2 1 c\n0 0 0 0\n",
]


@st.composite
def _dataset(draw):
    big = draw(st.integers(0, 4)) == 0
    n = draw(st.integers(2, 40 if big else 15))
    s = draw(st.integers(0, n - 1))
    g = draw(st.integers(0, n - 1).filter(lambda v: v != s))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase, "a"]))
    lab_st = st.text(alphabet=alpha, min_size=1, max_size=6)
    max_a = 120 if big else 60
    k = draw(st.integers(0, max_a))
    edges = []
    for _ in range(k):
        x = draw(st.integers(0, n - 1))
        y = draw(st.integers(0, n - 1))
        edges.append((x, y, draw(lab_st)))
    if draw(st.booleans()):
        # add a chain from s to g through some nodes
        mids = draw(st.lists(st.integers(0, n - 1), max_size=min(5, n)))
        path = [s] + mids + [g]
        for i in range(len(path) - 1):
            if len(edges) >= 400:
                break
            edges.append((path[i], path[i + 1], draw(lab_st)))
    edges = edges[:400]
    perm = draw(st.permutations(list(range(len(edges))))) if len(edges) <= 60 else list(range(len(edges)))
    edges = [edges[i] for i in perm]
    return (n, s, g, edges)


@st.composite
def _inputs(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=3))
    return _fmt(ds)


def inputs():
    return _inputs()
