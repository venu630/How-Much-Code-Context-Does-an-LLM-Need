# MASK_UNREACHABLE
from hypothesis import strategies as st


def fmt(mat):
    n = len(mat)
    lines = [str(n)]
    for row in mat:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


def floyd(n, edges):
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for a, b, w in edges:
        if w < d[a][b]:
            d[a][b] = w
            d[b][a] = w
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            dik = di[k]
            if dik == INF:
                continue
            for j in range(n):
                v = dik + dk[j]
                if v < di[j]:
                    di[j] = v
    return d


@st.composite
def graph_matrix(draw, perturb=False):
    n = draw(st.integers(1, 30))
    maxw = draw(st.sampled_from([3, 10, 100, 10**6, 10**9 // 30]))
    edges = []
    for v in range(1, n):
        p = draw(st.integers(0, v - 1))
        edges.append((p, v, draw(st.integers(1, maxw))))
    extra = draw(st.integers(0, min(60, n * (n - 1) // 2)))
    for _ in range(extra):
        if n < 2:
            break
        a = draw(st.integers(0, n - 1))
        b = draw(st.integers(0, n - 1))
        if a != b:
            edges.append((a, b, draw(st.integers(1, maxw))))
    d = floyd(n, edges)
    d = [[min(int(x), 10**9) for x in row] for row in d]
    for i in range(n):
        d[i][i] = 0
    if perturb and n >= 2:
        i = draw(st.integers(0, n - 1))
        j = draw(st.integers(0, n - 1))
        if i != j:
            v = draw(st.integers(1, 10**9))
            d[i][j] = v
            d[j][i] = v
    return fmt(d)


@st.composite
def random_matrix(draw):
    n = draw(st.integers(1, 30))
    hi = draw(st.sampled_from([2, 5, 20, 10**9]))
    lo = draw(st.sampled_from([1, max(1, hi // 2)]))
    d = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = draw(st.integers(lo, hi))
            d[i][j] = v
            d[j][i] = v
    return fmt(d)


def inputs():
    return st.one_of(
        graph_matrix(False),
        graph_matrix(True),
        random_matrix(),
    )


EXAMPLES = [
    "3\n0 1 3\n1 0 2\n3 2 0\n",
    "3\n0 1 3\n1 0 1\n3 1 0\n",
    "5\n0 21 18 11 28\n21 0 13 10 26\n18 13 0 23 13\n11 10 23 0 17\n28 26 13 17 0\n",
    "3\n0 1000000000 1000000000\n1000000000 0 1000000000\n1000000000 1000000000 0\n",
    "1\n0\n",
    "2\n0 1000000000\n1000000000 0\n",
    "4\n0 1 2 3\n1 0 1 2\n2 1 0 1\n3 2 1 0\n",
    "4\n0 1 1 1\n1 0 1 1\n1 1 0 1\n1 1 1 0\n",
    fmt([[abs(i - j) for j in range(30)] for i in range(30)]),
    fmt([[0 if i == j else 10**9 for j in range(30)] for i in range(30)]),
]
