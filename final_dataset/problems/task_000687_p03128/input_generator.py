import math
import string
import itertools
from hypothesis import strategies as st

COST = [0, 2, 5, 5, 4, 5, 6, 3, 7, 6]
MAXN = 400


def _reachable(digits, limit):
    r = [False] * (limit + 1)
    r[0] = True
    for i in range(1, limit + 1):
        for d in digits:
            c = COST[d]
            if i - c >= 0 and r[i - c]:
                r[i] = True
                break
    return [i for i in range(2, limit + 1) if r[i]]


EXAMPLES = [
    "20 4\n3 7 8 4\n",
    "101 9\n9 8 7 6 5 4 3 2 1\n",
    "15 3\n5 4 6\n",
    "2 1\n1\n",
    "7 1\n8\n",
    "6 2\n9 6\n",
    "3 2\n1 7\n",
    "400 9\n1 2 3 4 5 6 7 8 9\n",
    "399 3\n2 3 5\n",
    "11 4\n8 2 4 1\n",
]


@st.composite
def _gen(draw):
    m = draw(st.integers(min_value=1, max_value=9))
    subset = draw(st.lists(st.integers(min_value=1, max_value=9),
                           min_size=m, max_size=m, unique=True))
    order = draw(st.permutations(subset))
    limit = draw(st.sampled_from([20, 50, 150, MAXN]))
    reach = _reachable(order, limit)
    n = draw(st.sampled_from(reach))
    return "%d %d\n%s\n" % (n, len(order), " ".join(map(str, order)))


def inputs():
    return _gen()
