import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "2 5\n4 9\n2 4\n",
    "4 30\n6 18\n2 5\n3 10\n7 9\n",
    "1 100000\n1000000000 100000\n",
    "1 1\n1 1\n",
    "2 1\n5 1\n3 1\n",
    "3 3\n1 1\n1 1\n1 1\n",
    "5 10\n1000000000 100000\n1 2\n7 3\n7 3\n2 2\n",
    "30 30\n" + "".join("%d %d\n" % ((i * 37) % 50 + 1, (i % 3) + 1) for i in range(30)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    if n == 1:
        m = draw(st.one_of(st.integers(min_value=1, max_value=40),
                           st.integers(min_value=1, max_value=2000)))
    else:
        m = draw(st.integers(min_value=1, max_value=40))
    a_strat = st.one_of(st.integers(min_value=1, max_value=10),
                        st.integers(min_value=1, max_value=10**9),
                        st.just(10**9))
    b_strat = st.one_of(st.integers(min_value=1, max_value=10),
                        st.integers(min_value=1, max_value=100),
                        st.just(10**5))
    A = draw(st.lists(a_strat, min_size=n, max_size=n))
    B = draw(st.lists(b_strat, min_size=n, max_size=n))
    s = sum(B)
    if s < m:
        idx = draw(st.integers(min_value=0, max_value=n - 1))
        B[idx] = min(10**5, B[idx] + (m - s))
        s = sum(B)
        i = 0
        while s < m:
            add = min(10**5 - B[i], m - s)
            B[i] += add
            s += add
            i += 1
    lines = ["%d %d" % (n, m)]
    for a, b in zip(A, B):
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
