# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1 1\n",
    "10 2\n",
    "100 5\n",
    "100 1\n",
    "5 5\n",
    "3 3\n",
    "2 1\n",
    "99 4\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 5, 6, 100])))
    m = draw(st.integers(1, min(n, 5)))
    return f"{n} {m}\n"


def inputs():
    return _gen()
