import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 5\n1 2\n2 3\n2 4\n4 1\n4 3\n",
    "4 5\n1 2\n2 3\n2 4\n1 4\n4 3\n",
    "6 9\n1 2\n2 3\n3 4\n4 5\n5 6\n5 1\n5 2\n6 1\n6 2\n",
    "1 0\n",
    "2 2\n1 2\n2 1\n",
    "2 1\n1 2\n",
    _fmt(200, [(i, i % 200 + 1) for i in range(1, 201)]),
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(14, [(a, b) for a in range(1, 15) for b in range(1, 15) if a != b]),
    _fmt(10, [(i, i % 10 + 1) for i in range(1, 11)] + [(1, 5), (3, 8), (6, 2), (9, 4)]),
]


@st.composite
def _graph(draw):
    mode = draw(st.sampled_from(["random", "random", "dag", "cycle", "dense"]))
    if mode == "dense":
        n = draw(st.integers(2, 15))
    else:
        n = draw(st.integers(1, draw(st.sampled_from([5, 20, 60, 200]))))
    total = n * (n - 1)
    edges = set()
    if mode == "cycle" and n >= 2:
        L = draw(st.integers(2, n))
        perm = draw(st.permutations(list(range(1, n + 1))))
        cyc = perm[:L]
        for i in range(L):
            edges.add((cyc[i], cyc[(i + 1) % L]))
    if total > 0:
        cap = min(200 - len(edges), total)
        if cap > 0:
            idxs = draw(st.lists(st.integers(0, total - 1), unique=True, max_size=cap))
        else:
            idxs = []
        for idx in idxs:
            a = idx // (n - 1)
            b = idx % (n - 1)
            if b >= a:
                b += 1
            a += 1
            b += 1
            if mode == "dag":
                a, b = min(a, b), max(a, b)
            edges.add((a, b))
    if mode == "dag" and n >= 1:
        perm = draw(st.permutations(list(range(1, n + 1))))
        edges = {(perm[a - 1], perm[b - 1]) for a, b in edges}
    edges = list(edges)
    edges = draw(st.permutations(edges)) if len(edges) <= 200 else edges[:200]
    return _fmt(n, edges)


def inputs():
    return _graph()
