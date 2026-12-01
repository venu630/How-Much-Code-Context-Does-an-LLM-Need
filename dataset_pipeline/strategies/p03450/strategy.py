import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for l, r, d in edges:
        lines.append("%d %d %d" % (l, r, d))
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=60))
    maxpairs = n * (n - 1) // 2
    if maxpairs == 0:
        return "%d 0\n" % n
    max_m = min(200, maxpairs)
    if n == 2:
        pairs = [(1, 2)]
    else:
        pair_st = st.tuples(st.integers(1, n), st.integers(1, n)).filter(
            lambda t: t[0] != t[1]).map(lambda t: (min(t), max(t)))
        pairs = draw(st.lists(pair_st, min_size=1, max_size=max_m, unique=True))
    mode = draw(st.sampled_from(["consistent", "consistent", "perturb", "random"]))
    span = draw(st.sampled_from([0, 3, 100, 10000]))
    pot = draw(st.lists(st.integers(0, span), min_size=n, max_size=n))
    edges = []
    for a, b in pairs:
        if mode == "random":
            d = draw(st.integers(0, draw(st.sampled_from([2, 10000]))))
            if draw(st.booleans()):
                a, b = b, a
            edges.append((a, b, d))
        else:
            pa, pb = pot[a - 1], pot[b - 1]
            if pa > pb or (pa == pb and draw(st.booleans())):
                a, b = b, a
                pa, pb = pb, pa
            edges.append((a, b, pb - pa))
    if mode == "perturb":
        i = draw(st.integers(0, len(edges) - 1))
        l, r, d = edges[i]
        nd = d + 1 if d < 10000 else d - 1
        edges[i] = (l, r, nd)
    edges = draw(st.permutations(edges))
    return _fmt(n, list(edges))


def inputs():
    return _gen()


EXAMPLES = [
    "3 3\n1 2 1\n2 3 1\n1 3 2\n",
    "3 3\n1 2 1\n2 3 1\n1 3 5\n",
    "4 3\n2 1 1\n2 3 5\n3 4 2\n",
    "10 3\n8 7 100\n7 9 100\n9 8 100\n",
    "100 0\n",
    "1 0\n",
    "2 1\n2 1 0\n",
    _fmt(200, [(i, i + 1, 10000) for i in range(1, 200)]),
    _fmt(5, [(1, 2, 0), (2, 3, 0), (3, 4, 0), (4, 5, 0), (1, 5, 1)]),
    _fmt(6, [(4, 5, 3), (1, 2, 7), (5, 6, 2), (2, 3, 1), (4, 6, 5), (1, 3, 8)]),
]
