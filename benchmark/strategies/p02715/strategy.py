# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "3 200\n",
    "2 1\n",
    "100000 1\n",
    "2 100000\n",
    "100000 100000\n",
    "7 13\n",
    "99999 65536\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(2, 10),
        st.integers(2, 100000),
        st.sampled_from([2, 3, 100000]),
    ))
    k = draw(st.one_of(
        st.integers(1, 50),
        st.integers(1, 5000),
        st.sampled_from([1, 2, 100000]),
        st.integers(1, 100000),
    ))
    return f"{n} {k}\n"


def inputs():
    return _gen()
