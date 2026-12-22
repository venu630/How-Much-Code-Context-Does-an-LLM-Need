# MASK_UNREACHABLE
import math
from hypothesis import strategies as st

EXAMPLES = [
    "1 21\n",
    "100 100\n",
    "12 10\n",
    "1 1\n",
    "1 100\n",
    "100 1\n",
    "4 9\n",
    "6 25\n",
    "44 1\n",
    "2 5\n",
]


def _square_pairs():
    res = []
    for a in range(1, 101):
        for b in range(1, 101):
            v = int(str(a) + str(b))
            r = math.isqrt(v)
            if r * r == v:
                res.append((a, b))
    return res


def inputs():
    pairs = _square_pairs()
    rand = st.tuples(st.integers(1, 100), st.integers(1, 100))
    edge = st.tuples(st.sampled_from([1, 2, 9, 10, 11, 99, 100]),
                     st.sampled_from([1, 2, 9, 10, 11, 99, 100]))
    yes = st.sampled_from(pairs)
    return st.one_of(rand, edge, yes).map(lambda t: f"{t[0]} {t[1]}\n")
