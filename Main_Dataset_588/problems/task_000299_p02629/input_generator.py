import math
import string
import itertools
from hypothesis import strategies as st

MAXN = 1000000000000001

EXAMPLES = [
    "1\n",
    "2\n",
    "26\n",
    "27\n",
    "52\n",
    "702\n",
    "703\n",
    "18278\n",
    "123456789\n",
    "1000000000000001\n",
]


def _boundaries():
    res = []
    s = 0
    for i in range(1, 12):
        s += 26 ** i
        for d in (-27, -26, -2, -1, 0, 1, 2, 26, 27):
            v = s + d
            if 1 <= v <= MAXN:
                res.append(v)
    return sorted(set(res))


@st.composite
def _gen(draw):
    choice = draw(st.integers(0, 5))
    if choice == 0:
        n = draw(st.integers(1, 1000))
    elif choice == 1:
        n = draw(st.sampled_from(_boundaries()))
    elif choice == 2:
        k = draw(st.integers(1, MAXN // 26))
        n = 26 * k
    elif choice == 3:
        # numbers with specific base-26 structure
        length = draw(st.integers(1, 10))
        digits = draw(st.lists(st.sampled_from([0, 1, 25, 24, 13]), min_size=length, max_size=length))
        n = 0
        for d in digits:
            n = n * 26 + d
        n = max(1, min(MAXN, n))
    elif choice == 4:
        n = draw(st.integers(MAXN - 1000, MAXN))
    else:
        n = draw(st.integers(1, MAXN))
    return "%d\n" % n


def inputs():
    return _gen()
