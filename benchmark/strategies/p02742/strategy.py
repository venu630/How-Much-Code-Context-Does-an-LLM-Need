# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 5\n",
    "7 3\n",
    "1000000000 1000000000\n",
    "1 1\n",
    "1 1000000000\n",
    "1000000000 1\n",
    "2 2\n",
    "3 3\n",
    "999999999 999999999\n",
    "2 999999999\n",
]


@st.composite
def _pair(draw):
    val = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([1, 2, 3, 10**9, 10**9 - 1]),
    )
    h = draw(val)
    w = draw(val)
    return f"{h} {w}\n"


def inputs():
    return _pair()
