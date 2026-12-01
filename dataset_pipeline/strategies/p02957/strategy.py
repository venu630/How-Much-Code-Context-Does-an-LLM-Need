# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 16\n",
    "0 3\n",
    "998244353 99824435\n",
    "0 1\n",
    "0 2\n",
    "1000000000 0\n",
    "999999999 1000000000\n",
    "1000000000 999999998\n",
]

MAXV = 10**9


@st.composite
def _pair(draw):
    small = st.integers(min_value=0, max_value=10)
    large = st.integers(min_value=MAXV - 10, max_value=MAXV)
    full = st.integers(min_value=0, max_value=MAXV)
    val = st.one_of(small, large, full)
    a = draw(val)
    b = draw(val.filter(lambda x: x != a))
    return f"{a} {b}\n"


def inputs():
    return _pair()
