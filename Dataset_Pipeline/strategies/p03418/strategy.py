# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2\n",
    "10 0\n",
    "31415 9265\n",
    "1 0\n",
    "2 1\n",
    "100000 0\n",
    "100000 99999\n",
    "100000 50000\n",
    "3 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from([1, 2, 100000, 99999]),
    ))
    k = draw(st.one_of(
        st.integers(min_value=0, max_value=n - 1),
        st.sampled_from([0, n - 1, (n - 1) // 2]),
    ))
    return f"{n} {k}\n"


def inputs():
    return _gen()
