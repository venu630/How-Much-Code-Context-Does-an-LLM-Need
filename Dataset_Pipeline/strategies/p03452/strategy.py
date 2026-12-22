import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "3 3\n1 2 1\n2 3 1\n1 3 2\n",
    "3 3\n1 2 1\n2 3 1\n1 3 5\n",
    "4 3\n2 1 1\n2 3 5\n3 4 2\n",
    "10 3\n8 7 100\n7 9 100\n9 8 100\n",
    "100 0\n",
    "1 0\n",
    "2 1\n1 2 10000\n",
    "5 6\n1 2 0\n1 3 0\n2 4 0\n3 4 0\n4 5 0\n1 5 0\n",
    "5 6\n1 2 3\n1 3 4\n2 4 5\n3 4 4\n4 5 1\n1 5 9\n",
    "5 6\n1 2 3\n1 3 4\n2 4 5\n3 4 5\n4 5 1\n1 5 9\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 25))
    max_pairs = n * (n - 1) // 2
    m_cap = min(max_pairs, 60)
    if m_cap == 0:
        m = 0
    else:
        m = draw(st.one_of(st.integers(1, m_cap), st.integers(0, m_cap)))
    mode = draw(st.sampled_from(["consistent", "random"]))
    if mode == "consistent":
        xmax = draw(st.sampled_from([0, 3, 50, 10000]))
        x = draw(st.lists(st.integers(0, xmax), min_size=n, max_size=n))
        key = [(x[i], i) for i in range(n)]
    else:
        perm = draw(st.permutations(list(range(n))))
        key = [(perm[i], i) for i in range(n)]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    if m > 0:
        idxs = draw(st.lists(st.integers(0, len(pairs) - 1), min_size=m, max_size=m, unique=True))
    else:
        idxs = []
    edges = []
    for k in idxs:
        a, b = pairs[k]
        if key[a] > key[b]:
            a, b = b, a
        # edge a -> b, key[a] < key[b]
        if mode == "consistent":
            d = x[b] - x[a]
        else:
            d = draw(st.integers(0, 10000))
        edges.append([a, b, d])
    if mode == "consistent" and edges and draw(st.booleans()):
        t = draw(st.integers(0, len(edges) - 1))
        edges[t][2] = draw(st.integers(0, 10000))
    lines = ["%d %d" % (n, len(edges))]
    for a, b, d in edges:
        lines.append("%d %d %d" % (a + 1, b + 1, d))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
