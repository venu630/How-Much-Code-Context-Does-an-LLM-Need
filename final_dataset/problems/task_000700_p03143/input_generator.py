import itertools
import string
import math
from hypothesis import strategies as st

EXAMPLES = [
    "4 4\n2 3 5 7\n1 2 7\n1 3 9\n2 3 12\n3 4 18\n",
    "6 10\n4 4 1 1 1 7\n3 5 19\n2 5 20\n4 5 8\n1 6 16\n2 3 9\n3 6 16\n3 4 1\n2 6 20\n2 4 19\n1 2 9\n",
    "10 9\n81 16 73 7 2 61 86 38 90 28\n6 8 725\n3 10 12\n1 4 558\n4 9 615\n5 6 942\n8 9 918\n2 7 720\n4 7 292\n7 10 414\n",
    "1 0\n5\n",
    "2 1\n1 1\n1 2 3\n",
    "2 1\n1000000000 1000000000\n1 2 1000000000\n",
    "3 3\n1 1 1\n1 2 3\n2 3 3\n1 3 3\n",
    "8 7\n1 1 1 1 1 1 1 1\n1 2 1\n2 3 2\n3 4 3\n4 5 4\n5 6 5\n6 7 6\n7 8 7\n",
    "6 5\n1 2 3 4 5 6\n1 2 100\n1 3 2\n1 4 6\n1 5 10\n1 6 21\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        xmax, ymax = 10, 30
    elif mode == 1:
        xmax, ymax = 100, 3000
    else:
        xmax, ymax = 10**9, 10**9
    X = draw(st.lists(st.integers(min_value=1, max_value=xmax), min_size=n, max_size=n))
    perm = draw(st.permutations(list(range(n))))
    tree = set()
    for i in range(1, n):
        par = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[par]
        tree.add((min(a, b), max(a, b)))
    edges = sorted(tree)
    nontree = [(a, b) for a in range(n) for b in range(a + 1, n) if (a, b) not in tree]
    if nontree:
        extra = draw(st.lists(st.sampled_from(nontree), unique=True,
                              max_size=min(len(nontree), 120)))
        edges = edges + extra
    edges = draw(st.permutations(edges)) if edges else []
    lines = ["%d %d" % (n, len(edges)), " ".join(map(str, X))]
    for a, b in edges:
        y = draw(st.integers(min_value=1, max_value=ymax))
        lines.append("%d %d %d" % (a + 1, b + 1, y))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
