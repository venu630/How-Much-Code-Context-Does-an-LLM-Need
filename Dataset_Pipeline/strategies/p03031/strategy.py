import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, bulbs, ps):
    lines = [f"{n} {len(bulbs)}"]
    for b in bulbs:
        lines.append(" ".join(map(str, [len(b)] + list(b))))
    lines.append(" ".join(map(str, ps)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 2\n2 1 2\n1 2\n0 1\n",
    "2 3\n2 1 2\n1 1\n1 2\n0 0 1\n",
    "5 2\n3 1 2 5\n2 2 3\n1 0\n",
    "1 1\n1 1\n0\n",
    "1 1\n1 1\n1\n",
    _fmt(10, [list(range(1, 11))] * 10, [0] * 10),
    _fmt(10, [[i] for i in range(1, 11)], [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]),
    _fmt(10, [list(range(1, k + 1)) for k in range(1, 11)], [1] * 10),
    _fmt(10, [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 1, 5], [2, 3], [6, 7], [3]], [0, 1, 0, 1, 1, 0, 1]),
    _fmt(3, [[1, 2], [2, 3], [1, 3], [3, 1]], [1, 1, 0, 0]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 10))
    m = draw(st.integers(1, 10))
    repeat = draw(st.booleans())
    if repeat:
        pool = draw(st.lists(st.integers(1, n), min_size=1, max_size=3))
    bulbs = []
    for _ in range(m):
        if repeat:
            k = draw(st.sampled_from(pool))
        else:
            k = draw(st.integers(1, n))
        perm = draw(st.permutations(list(range(1, n + 1))))
        bulbs.append(list(perm[:k]))
    ps = draw(st.lists(st.integers(0, 1), min_size=m, max_size=m))
    return _fmt(n, bulbs, ps)


def inputs():
    return _gen()
