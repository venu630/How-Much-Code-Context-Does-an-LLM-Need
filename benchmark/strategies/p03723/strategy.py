# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 12 20\n",
    "14 14 14\n",
    "454 414 444\n",
    "1 1 1\n",
    "1000000000 1000000000 1000000000\n",
    "536870912 536870912 536870912\n",
    "536870912 268435456 805306368\n",
    "999999999 1000000000 1\n",
    "2 2 4\n",
    "1000000000 999999998 999999996\n",
]


@st.composite
def _structured(draw):
    k = draw(st.integers(min_value=1, max_value=29))
    p = 1 << k
    maxm = 10**9 // p
    vals = []
    for _ in range(3):
        m = draw(st.integers(min_value=1, max_value=max(1, maxm)))
        off = draw(st.sampled_from([0, 0, 0, p // 2, p // 4 if p >= 4 else 0]))
        v = m * p + off
        if v > 10**9:
            v = m * p
        if v < 1:
            v = 1
        vals.append(v)
    return vals


@st.composite
def _equal(draw):
    v = draw(st.integers(min_value=1, max_value=10**9))
    return [v, v, v]


@st.composite
def _random(draw):
    return [draw(st.integers(min_value=1, max_value=10**9)) for _ in range(3)]


@st.composite
def _small(draw):
    return [draw(st.integers(min_value=1, max_value=50)) for _ in range(3)]


def inputs():
    @st.composite
    def gen(draw):
        vals = draw(st.one_of(_structured(), _equal(), _random(), _small()))
        return "%d %d %d\n" % tuple(vals)
    return gen()
