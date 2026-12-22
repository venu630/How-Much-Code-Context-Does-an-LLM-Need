import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "5 3\n-30 -10 10 20 50\n",
    "3 2\n10 20 30\n",
    "1 1\n0\n",
    "8 5\n-9 -7 -4 -3 1 2 3 4\n",
    "2 2\n-100000000 100000000\n",
    "4 2\n-5 -1 0 3\n",
    "6 6\n-3 -2 -1 0 1 2\n",
    "5 3\n-50 -40 -30 -20 -10\n",
    "4 3\n-1 100 200 300\n",
    "7 4\n-100000000 -99999999 -5 0 7 99999999 100000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 60), st.integers(1, 200)))
    scale = draw(st.sampled_from([10, 300, 1000, 10**5, 10**8]))
    lo = min(10**8, max(scale, n + 2))
    mode = draw(st.sampled_from(["mixed", "mixed", "mixed", "mixed", "pos", "neg"]))
    if mode == "mixed":
        a = draw(st.integers(0, n))  # negatives
        b = n - a
        neg = draw(st.lists(st.integers(-lo, -1), min_size=a, max_size=a, unique=True))
        pos = draw(st.lists(st.integers(0, lo), min_size=b, max_size=b, unique=True))
        xs = sorted(neg + pos)
    elif mode == "pos":
        xs = sorted(draw(st.lists(st.integers(0, lo), min_size=n, max_size=n, unique=True)))
    else:
        xs = sorted(draw(st.lists(st.integers(-lo, -1), min_size=n, max_size=n, unique=True)))
    numneg = sum(1 for x in xs if x < 0)
    # bias K so loop body executes: K-2 < numneg, K>=2
    if n >= 2 and numneg >= 1 and draw(st.booleans()):
        k = draw(st.integers(2, min(n, numneg + 1)))
    else:
        k = draw(st.integers(1, n))
    return f"{n} {k}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
