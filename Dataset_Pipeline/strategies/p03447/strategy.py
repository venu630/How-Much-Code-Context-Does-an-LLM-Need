# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1234\n150\n100\n",
    "1000\n108\n108\n",
    "579\n123\n456\n",
    "7477\n549\n593\n",
    "2\n1\n1\n",
    "10000\n1000\n1000\n",
    "10000\n1\n1\n",
    "10000\n1\n1000\n",
    "2000\n1000\n1000\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(st.integers(1, 1000), st.sampled_from([1, 1000])))
    b = draw(st.one_of(st.integers(1, 1000), st.sampled_from([1, 1000])))
    x = draw(st.one_of(st.integers(a + b, 10000), st.sampled_from([a + b, 10000])))
    return f"{x}\n{a}\n{b}\n"


def inputs():
    return _gen()
