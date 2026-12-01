# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 5 0\n0 1 2\n0 2 3\n1 2 -5\n1 3 1\n2 3 2\n",
    "4 6 0\n0 1 2\n0 2 3\n1 2 -5\n1 3 1\n2 3 2\n3 1 0\n",
    "4 5 1\n0 1 2\n0 2 3\n1 2 -5\n1 3 1\n2 3 2\n",
    "1 0 0\n",
    "3 2 0\n1 2 -5\n2 1 3\n",
    "2 2 0\n0 1 -1\n1 0 0\n",
    "5 4 4\n4 3 -10000\n3 2 -10000\n2 1 -10000\n1 0 -10000\n",
    "3 3 1\n0 1 10000\n1 2 -10000\n2 0 0\n",
]


def _format(n, edges, r):
    lines = ["%d %d %d" % (n, len(edges), r)]
    for s, t, d in edges:
        lines.append("%d %d %d" % (s, t, d))
    return "\n".join(lines) + "\n"


@st.composite
def _graph(draw):
    n = draw(st.integers(1, 30))
    r = draw(st.integers(0, n - 1))
    if n == 1:
        return _format(1, [], 0)
    mode = draw(st.sampled_from(["any", "dag", "any"]))
    maxe = min(n * (n - 1), 150)
    pairs = draw(
        st.lists(
            st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)).filter(
                lambda p: p[0] != p[1]
            ),
            max_size=maxe,
        )
    )
    if mode == "dag":
        pairs = [(min(a, b), max(a, b)) for a, b in pairs]
    seen = set()
    uniq = []
    for p in pairs:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    wkind = draw(st.sampled_from(["full", "small", "nonneg"]))
    if wkind == "full":
        ws = st.integers(-10000, 10000)
    elif wkind == "small":
        ws = st.integers(-5, 10)
    else:
        ws = st.integers(0, 10000)
    edges = [(a, b, draw(ws)) for a, b in uniq]
    return _format(n, edges, r)


def inputs():
    return _graph()
