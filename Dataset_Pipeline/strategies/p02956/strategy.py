# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n-1 3\n2 1\n3 -2\n",
    "4\n1 4\n2 1\n3 3\n4 2\n",
    "10\n19 -11\n-3 -12\n5 3\n3 -15\n8 -14\n-9 -20\n10 -9\n0 2\n-7 17\n6 -6\n",
    "1\n0 0\n",
    "1\n-1000000000 1000000000\n",
    "2\n-1000000000 -1000000000\n1000000000 1000000000\n",
    "2\n1 2\n2 1\n",
    "5\n1 1\n2 2\n3 3\n4 4\n5 5\n",
    "5\n1 5\n2 4\n3 3\n4 2\n5 1\n",
]


def _fmt(xs, ys):
    lines = [str(len(xs))]
    for x, y in zip(xs, ys):
        lines.append(f"{x} {y}")
    return "\n".join(lines) + "\n"


@st.composite
def _points(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "wide", "perm"]))
    if mode == "perm":
        xs = list(range(1, n + 1))
        ys = draw(st.permutations(list(range(1, n + 1))))
        ys = list(ys)
        xs = draw(st.permutations(xs))
        xs = list(xs)
    else:
        lo, hi = (-max(n * 2, 10), max(n * 2, 10)) if mode == "small" else (-10**9, 10**9)
        xs = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n, unique=True))
        ys = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n, unique=True))
    return _fmt(xs, ys)


def inputs():
    return _points()
