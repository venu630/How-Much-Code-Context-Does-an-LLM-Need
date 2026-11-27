# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "20 2 5\n",
    "10 1 2\n",
    "100 4 16\n",
    "1 1 1\n",
    "10000 1 36\n",
    "10000 36 36\n",
    "9999 36 36\n",
    "1 2 36\n",
    "5000 10 20\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10000),
        st.integers(min_value=1, max_value=30),
        st.sampled_from([1, 9, 10, 99, 100, 999, 1000, 9999, 10000]),
    ))
    a = draw(st.integers(min_value=1, max_value=36))
    b = draw(st.integers(min_value=a, max_value=36))
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
