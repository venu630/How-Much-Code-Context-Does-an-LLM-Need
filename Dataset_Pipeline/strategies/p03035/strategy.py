# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "30 100\n",
    "12 100\n",
    "0 100\n",
    "5 2\n",
    "6 1000\n",
    "13 2\n",
    "100 1000\n",
    "0 2\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(
        st.integers(min_value=0, max_value=100),
        st.sampled_from([0, 5, 6, 12, 13, 100]),
    ))
    b = 2 * draw(st.one_of(
        st.integers(min_value=1, max_value=500),
        st.sampled_from([1, 500]),
    ))
    return f"{a} {b}\n"


def inputs():
    return _gen()
