# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "5 3\n",
    "31415 9265\n",
    "35897 932\n",
    "1 1\n",
    "200000 200000\n",
    "200000 1\n",
    "200000 2\n",
    "1 200000\n",
    "100000 99999\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 20), st.integers(1, 200000), st.just(200000)))
    k = draw(st.one_of(st.integers(1, 20), st.integers(1, 200000), st.just(200000)))
    return f"{n} {k}\n"


def inputs():
    return _gen()
