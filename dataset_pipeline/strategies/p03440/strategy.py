import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "7 5\n1 2 3 4 5 6 7\n3 0\n4 0\n1 2\n1 3\n5 6\n",
    "5 0\n3 1 4 1 5\n",
    "1 0\n5\n",
    "2 0\n1000000000 1000000000\n",
    "2 1\n7 3\n1 0\n",
    "4 0\n1 2 3 4\n",
    "6 2\n5 1 1 5 2 2\n0 1\n2 3\n",
    "8 5\n9 8 7 6 5 4 3 2\n0 1\n1 2\n2 3\n4 5\n6 7\n",
    "200 199\n" + " ".join(str(i + 1) for i in range(200)) + "\n"
    + "".join("%d %d\n" % (i, i + 1) for i in range(199)),
    "10 6\n1 1 1 1 1 1 1 1 1 1\n0 1\n0 2\n0 3\n4 5\n4 6\n7 8\n",
]


@st.composite
def _forest(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 60), st.integers(1, 200)))
    mode = draw(st.sampled_from(["dense", "dense", "sparse", "mixed"]))
    if mode == "dense":
        thr = 9
    elif mode == "sparse":
        thr = 3
    else:
        thr = draw(st.integers(0, 10))
    edges = []
    for i in range(1, n):
        r = draw(st.integers(0, 9))
        if r < thr:
            p = draw(st.integers(0, i - 1))
            edges.append((p, i))
    perm = draw(st.permutations(list(range(n))))
    edges = [(perm[u], perm[v]) for u, v in edges]
    if edges:
        order = draw(st.permutations(list(range(len(edges)))))
        edges = [edges[k] for k in order]
        new_edges = []
        for u, v in edges:
            if draw(st.booleans()):
                u, v = v, u
            new_edges.append((u, v))
        edges = new_edges
    vmax = draw(st.sampled_from([3, 10, 1000, 10**9]))
    a = draw(st.lists(st.integers(1, vmax), min_size=n, max_size=n))
    lines = ["%d %d" % (n, len(edges)), " ".join(map(str, a))]
    for u, v in edges:
        lines.append("%d %d" % (u, v))
    return "\n".join(lines) + "\n"


def inputs():
    return _forest()
