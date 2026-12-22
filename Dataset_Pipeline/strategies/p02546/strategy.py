# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 0 1\n",
    "6 0 1001\n",
    "1000 0 16\n",
    "10000000000 0 99959\n",
    "10000000000 0 100000\n",
    "5 0 2\n",
    "123456789 0 777\n",
]

@st.composite
def _case(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=10**10),
        st.sampled_from([1, 10**10]),
    ))
    m = draw(st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=10**5),
        st.sampled_from([1, 10**5]),
    ))
    return "%d 0 %d\n" % (n, m)

def inputs():
    return _case()
