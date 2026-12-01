# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "3 1\n",
    "8 5\n",
    "1 1\n",
    "100 100\n",
    "100 1\n",
    "100 2\n",
    "2 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=n),
        st.sampled_from([1, n]),
    ))
    return f"{n} {k}\n"


def inputs():
    return _gen()
