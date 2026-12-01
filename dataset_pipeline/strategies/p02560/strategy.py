import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "5\n4 10 6 3\n6 5 4 3\n1 1 0 0\n31415 92653 58979 32384\n1000000000 1000000000 999999999 999999999\n",
    "1\n1 1 0 0\n",
    "1\n1000000000 1000000000 0 999999999\n",
    "3\n1000000000 999999999 999999998 999999998\n1000000000 701408733 433494437 0\n1000000000 1 0 0\n",
    "4\n1 1000000000 999999999 999999999\n2 3 2 2\n10 7 3 5\n5 1000000000 1 0\n",
    "2\n1000000000 832040 514229 832039\n999999999 102334155 63245986 12345\n",
]

FIBS = [1, 2]
for _ in range(42):
    FIBS.append(FIBS[-1] + FIBS[-2])
FIBS = [f for f in FIBS if f <= 10**9]


@st.composite
def case(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        n = draw(st.integers(1, 20))
        m = draw(st.integers(1, 20))
    elif kind == 1:
        n = draw(st.integers(1, 10**9))
        m = draw(st.integers(1, 10**9))
    elif kind == 2:
        # fibonacci-like: many iterations
        i = draw(st.integers(1, len(FIBS) - 1))
        m = FIBS[i]
        a = FIBS[i - 1] % m
        n = draw(st.sampled_from([10**9, draw(st.integers(1, 10**9))]))
        b = draw(st.integers(0, m - 1))
        return f"{n} {m} {a} {b}"
    elif kind == 3:
        n = draw(st.sampled_from([1, 2, 10**9, 10**9 - 1]))
        m = draw(st.sampled_from([1, 2, 10**9, 10**9 - 1, 999999937]))
    else:
        n = draw(st.integers(1, 1000))
        m = draw(st.integers(1, 1000))
    a = draw(st.one_of(st.integers(0, m - 1), st.sampled_from([0, m - 1])))
    b = draw(st.one_of(st.integers(0, m - 1), st.sampled_from([0, m - 1])))
    return f"{n} {m} {a} {b}"


@st.composite
def _inputs(draw):
    cases = draw(st.lists(case(), min_size=1, max_size=200))
    return f"{len(cases)}\n" + "\n".join(cases) + "\n"


def inputs():
    return _inputs()
