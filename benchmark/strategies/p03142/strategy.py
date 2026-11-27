import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges, m):
    lines = ["%d %d" % (n, m)]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=draw(st.sampled_from([5, 10, 40, 120]))))
    labels = draw(st.permutations(list(range(1, n + 1))))
    # parent index in build order
    par = [-1, 0, 1]
    for k in range(3, n):
        style = draw(st.sampled_from(["any", "chain", "root"]))
        if style == "chain":
            par.append(k - 1)
        elif style == "root":
            par.append(0)
        else:
            par.append(draw(st.integers(min_value=0, max_value=k - 1)))
    tree_edges = [(labels[par[k]], labels[k]) for k in range(1, n)]
    # ancestor-descendant pairs excluding parent
    cand = []
    for k in range(1, n):
        a = par[par[k]] if par[k] >= 0 else -1
        while a >= 0:
            cand.append((labels[a], labels[k]))
            a = par[a]
    max_m = min(len(cand), 150)
    m = draw(st.integers(min_value=1, max_value=max_m))
    extra = draw(st.lists(st.sampled_from(cand), min_size=m, max_size=m, unique=True))
    all_edges = tree_edges + extra
    all_edges = draw(st.permutations(all_edges))
    return _fmt(n, all_edges, m)


def inputs():
    return _gen()


EXAMPLES = [
    "3 1\n1 2\n1 3\n2 3\n",
    "6 3\n2 1\n2 3\n4 1\n4 2\n6 1\n2 6\n4 6\n6 5\n",
    "3 1\n3 2\n2 1\n3 1\n",
    "4 3\n1 2\n2 3\n3 4\n1 3\n1 4\n2 4\n",
    "5 1\n5 4\n4 3\n5 2\n5 1\n5 3\n",
    "5 6\n2 1\n1 3\n3 4\n4 5\n2 3\n2 4\n2 5\n1 4\n1 5\n3 5\n",
    "6 2\n6 5\n5 4\n6 3\n3 2\n3 1\n6 4\n6 1\n",
]
