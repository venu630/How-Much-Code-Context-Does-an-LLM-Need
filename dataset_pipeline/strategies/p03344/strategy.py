import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, ab, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in ab:
        lines.append(f"{a} {b}")
    for u, v in edges:
        lines.append(f"{u} {v}")
    return "\n".join(lines) + "\n"


def _cycle_example():
    n = 200
    ab = [((i * 7919) % 1000000000 + 1, (i * 104729) % 1000000000 + 1) for i in range(n)]
    edges = [(i, i + 1) for i in range(1, n)] + [(1, n), (50, 150)]
    return _fmt(n, ab, edges)


EXAMPLES = [
    "4 5\n3 1\n1 2\n4 1\n6 2\n1 2\n2 3\n2 4\n1 4\n3 4\n",
    "5 8\n6 4\n15 13\n15 19\n15 1\n20 7\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 5\n4 5\n",
    "9 10\n131 2\n98 79\n242 32\n231 38\n382 82\n224 22\n140 88\n209 70\n164 64\n6 8\n1 6\n1 4\n1 3\n4 7\n4 9\n3 7\n3 9\n5 9\n2 5\n",
    "3 3\n1 1\n1 1\n1 1\n1 2\n2 3\n1 3\n",
    "3 3\n1000000000 1000000000\n1000000000 1000000000\n1000000000 1000000000\n1 2\n2 3\n1 3\n",
    "4 6\n5 1\n1 5\n10 3\n2 2\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    _cycle_example(),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=draw(st.sampled_from([5, 10, 40, 80]))))
    perm = draw(st.permutations(list(range(1, n + 1))))
    tree = set()
    for i in range(1, n):
        p = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[p]
        tree.add((min(a, b), max(a, b)))
    nontree = [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1) if (u, v) not in tree]
    extra = draw(st.lists(st.sampled_from(nontree), unique=True, min_size=1,
                          max_size=min(len(nontree), 60)))
    edges = list(tree) + extra
    edges = draw(st.permutations(edges))
    mode = draw(st.sampled_from(["small", "mid", "big"]))
    hi = {"small": 10, "mid": 1000, "big": 10 ** 9}[mode]
    ab = draw(st.lists(st.tuples(st.integers(1, hi), st.integers(1, hi)), min_size=n, max_size=n))
    return _fmt(n, ab, edges)


def inputs():
    return _gen()
