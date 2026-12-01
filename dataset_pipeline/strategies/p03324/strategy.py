# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0 5\n",
    "1 11\n",
    "2 85\n",
    "0 1\n",
    "0 100\n",
    "1 100\n",
    "2 100\n",
    "2 1\n",
    "0 99\n",
]


@st.composite
def _gen(draw):
    d = draw(st.integers(min_value=0, max_value=2))
    n = draw(st.one_of(st.sampled_from([1, 99, 100]), st.integers(min_value=1, max_value=100)))
    return f"{d} {n}\n"


def inputs():
    return _gen()
