# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2919\n",
    "22 3051\n",
    "1 0\n",
    "100 4111\n",
    "9 4111\n",
    "10 0\n",
    "11 1234\n",
    "1 4111\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 12), st.integers(1, 100), st.sampled_from([1, 9, 10, 11, 100])))
    r = draw(st.one_of(st.integers(0, 4111), st.sampled_from([0, 4111])))
    return f"{n} {r}\n"


def inputs():
    return _gen()
