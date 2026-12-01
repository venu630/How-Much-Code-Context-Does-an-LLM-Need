import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(A):
    n = len(A)
    return str(n) + "\n" + "".join(" ".join(map(str, row)) + "\n" for row in A)


def _apsp(n, edges):
    INF = 10**30
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for u, v, w in edges:
        if w < d[u][v]:
            d[u][v] = w
            d[v][u] = w
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            dik = di[k]
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return d


@st.composite
def _graph_matrix(draw, n, maxw):
    edges = []
    # spanning tree
    for v in range(1, n):
        u = draw(st.integers(0, v - 1))
        edges.append((u, v, draw(st.integers(1, maxw))))
    extra = draw(st.integers(0, n * 2))
    for _ in range(extra):
        u = draw(st.integers(0, n - 1))
        v = draw(st.integers(0, n - 1))
        if u != v:
            edges.append((u, v, draw(st.integers(1, maxw))))
    return _apsp(n, edges)


@st.composite
def _inputs(draw):
    n = draw(st.one_of(st.integers(1, 4), st.integers(1, 30)))
    mode = draw(st.sampled_from(["graph", "graph", "graph", "random", "perturb"]))
    maxw = draw(st.sampled_from([1, 2, 5, 10, 100, 10**9 // 30]))
    if mode == "random":
        hi = draw(st.sampled_from([3, 10, 10**9]))
        A = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                x = draw(st.integers(1, hi))
                A[i][j] = A[j][i] = x
        return _fmt(A)
    A = draw(_graph_matrix(n, maxw))
    if mode == "perturb" and n >= 2:
        i = draw(st.integers(0, n - 2))
        j = draw(st.integers(i + 1, n - 1))
        delta = draw(st.integers(-3, 3))
        x = min(10**9, max(1, A[i][j] + delta))
        A[i][j] = A[j][i] = x
    return _fmt(A)


def inputs():
    return _inputs()


EXAMPLES = [
    "3\n0 1 3\n1 0 2\n3 2 0\n",
    "3\n0 1 3\n1 0 1\n3 1 0\n",
    "5\n0 21 18 11 28\n21 0 13 10 26\n18 13 0 23 13\n11 10 23 0 17\n28 26 13 17 0\n",
    "3\n0 1000000000 1000000000\n1000000000 0 1000000000\n1000000000 1000000000 0\n",
    "1\n0\n",
    "2\n0 7\n7 0\n",
    "4\n0 1 2 3\n1 0 1 2\n2 1 0 1\n3 2 1 0\n",
    "4\n0 1 1 1\n1 0 1 1\n1 1 0 1\n1 1 1 0\n",
    "4\n0 2 2 2\n2 0 4 4\n2 4 0 4\n2 4 4 0\n",
]
