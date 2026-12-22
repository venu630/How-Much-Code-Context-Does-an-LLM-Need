from hypothesis import strategies as st

# The reference program reads "X K D" (three integers on one line).
# Constraints: -10**15 <= X <= 10**15, 1 <= K <= 10**15, 1 <= D <= 10**15.

LIM = 10 ** 15

EXAMPLES = [
    "6 2 4\n",
    "7 4 3\n",
    "10 1 2\n",
    "1000000000000000 1000000000000000 1000000000000000\n",
    "-7 5 3\n",   # region: lines 37-39
    "-7 4 3\n",   # region: lines 34-36
    "-5 3 3\n",   # region: lines 31-33
    "-5 2 3\n",   # region: lines 28-30
    "-1 1 3\n",   # region
    "0 1 1\n",
]


@st.composite
def _region(draw):
    d = draw(st.one_of(st.integers(2, 20), st.integers(2, 1000), st.integers(2, LIM)))
    r = draw(st.integers(1, d - 1))
    maxt = (LIM - r) // d
    t = draw(st.one_of(st.integers(0, min(maxt, 10)), st.integers(0, maxt)))
    x = -(t * d + r)
    k = draw(st.one_of(st.integers(t + 1, min(LIM, t + 10)), st.integers(t + 1, LIM)))
    return "%d %d %d\n" % (x, k, d)


@st.composite
def _general(draw):
    x = draw(st.one_of(st.integers(-20, 20), st.integers(-LIM, LIM)))
    k = draw(st.one_of(st.integers(1, 20), st.integers(1, LIM)))
    d = draw(st.one_of(st.integers(1, 20), st.integers(1, LIM)))
    return "%d %d %d\n" % (x, k, d)


def inputs():
    return st.one_of(_region(), _region(), _general())
