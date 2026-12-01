import math
from hypothesis import strategies as st

LIM = 10**9

EXAMPLES = [
    "2 3 9\n",
    "2 3 10\n",
    "1 1 1\n",
    "1 1 4\n",
    "1 1 5\n",
    "1000000000 1000000000 1000000000\n",
    "249999999 250000000 999999998\n",
    "250000000 250000000 1000000000\n",
    "1 999999999 1000000000\n",
    "16 25 82\n",
]


def _clip(x):
    return max(1, min(LIM, x))


@st.composite
def _near_boundary(draw):
    a = draw(st.integers(1, LIM // 4))
    b = draw(st.integers(1, LIM // 4))
    if draw(st.booleans()):
        # perfect squares -> exact equality possible
        x = draw(st.integers(1, 15000))
        y = draw(st.integers(1, 15000))
        a, b = x * x, y * y
    s = a + b + math.isqrt(4 * a * b)
    d = draw(st.integers(-3, 3))
    c = _clip(s + d)
    return f"{a} {b} {c}\n"


@st.composite
def _small(draw):
    a = draw(st.integers(1, 100))
    b = draw(st.integers(1, 100))
    c = draw(st.integers(1, 500))
    return f"{a} {b} {c}\n"


@st.composite
def _random(draw):
    v = st.one_of(st.integers(1, LIM), st.integers(LIM - 1000, LIM), st.integers(1, 1000))
    a = draw(v)
    b = draw(v)
    c = draw(v)
    return f"{a} {b} {c}\n"


def inputs():
    return st.one_of(_near_boundary(), _near_boundary(), _small(), _random())
