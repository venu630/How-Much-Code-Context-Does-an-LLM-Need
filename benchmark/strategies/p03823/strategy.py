import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "5 3 7\n1\n3\n6\n9\n12\n",
    "7 5 3\n0\n2\n4\n7\n8\n11\n15\n",
    "8 2 9\n3\n4\n5\n13\n15\n22\n26\n32\n",
    "3 3 4\n5\n6\n7\n",
    "1 1 1\n0\n",
    "2 1000000000000000000 1000000000000000000\n0\n1000000000000000000\n",
    "6 4 4\n0\n1\n4\n5\n8\n9\n",
    "10 3 2\n0\n1\n3\n4\n6\n7\n9\n10\n12\n13\n",
    "4 1 1\n0\n1\n2\n3\n",
    "5 999999999999999999 1\n0\n1\n999999999999999999\n1000000000000000000\n1000000000000000000\n".replace("1000000000000000000\n1000000000000000000\n", "1000000000000000000\n") if False else
    "4 999999999999999999 1\n0\n1\n999999999999999999\n1000000000000000000\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    n = draw(st.integers(1, 60)) if mode != 9 else draw(st.integers(100, 200))
    big = draw(st.integers(0, 6)) == 0
    if big:
        gmax = 10**18 // max(n, 1)
        gaps = [draw(st.integers(1, gmax)) for _ in range(n - 1)]
        start = draw(st.integers(0, 10**18 - sum(gaps)))
    else:
        gmax = draw(st.sampled_from([2, 3, 5, 10, 30]))
        gaps = [draw(st.integers(1, gmax)) for _ in range(n - 1)]
        start = draw(st.integers(0, 20))
    S = [start]
    for g in gaps:
        S.append(S[-1] + g)
    if n >= 3:
        m = min(gaps[i] + gaps[i + 1] for i in range(n - 2))
    else:
        m = 10**18
    m = min(m, 10**18)
    choice = draw(st.integers(0, 9))
    if choice < 8:
        small = draw(st.integers(1, m))
    else:
        small = draw(st.integers(1, min(m + 2, 10**18)))
    lb_kind = draw(st.integers(0, 3))
    if lb_kind == 0:
        large = draw(st.integers(small, 10**18))
    elif lb_kind == 1:
        large = small
    else:
        span = S[-1] - S[0] + 2
        large = draw(st.integers(small, min(10**18, max(small, span))))
    if draw(st.booleans()):
        A, B = small, large
    else:
        A, B = large, small
    return f"{n} {A} {B}\n" + "".join(f"{x}\n" for x in S)


def inputs():
    return _gen()
