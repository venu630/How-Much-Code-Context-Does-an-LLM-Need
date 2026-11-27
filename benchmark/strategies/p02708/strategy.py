# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "200000 200001\n",
    "141421 35623\n",
    "1 1\n",
    "1 2\n",
    "200000 1\n",
    "2 3\n",
    "10 5\n",
    "199999 100000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=200000),
        st.sampled_from([1, 2, 200000, 199999]),
    ))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=n + 1),
        st.sampled_from([1, n + 1, max(1, n)]),
    ))
    return f"{n} {k}\n"


def inputs():
    return _gen()
