# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1\n",
    "4 -2\n",
    "0 0\n",
    "1000 1000\n",
    "-1000 -1000\n",
    "-1000 1000\n",
    "1000 -1000\n",
    "1 1\n",
    "-1 0\n",
    "0 -1\n",
]


@st.composite
def _pair(draw):
    v = st.one_of(
        st.integers(min_value=-1000, max_value=1000),
        st.sampled_from([-1000, -1, 0, 1, 2, 1000]),
    )
    a = draw(v)
    b = draw(v)
    return f"{a} {b}\n"


def inputs():
    return _pair()
