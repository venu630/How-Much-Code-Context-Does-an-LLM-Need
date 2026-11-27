# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n",
    "2000 3\n",
    "1 1\n",
    "2 1\n",
    "3 2\n",
    "2000 1000\n",
    "1999 1000\n",
    "2000 1\n",
    "10 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(min_value=1, max_value=20),
                       st.integers(min_value=1, max_value=2000),
                       st.sampled_from([1999, 2000])))
    kmax = (n + 1) // 2
    k = draw(st.one_of(st.integers(min_value=1, max_value=kmax),
                       st.sampled_from([1, kmax])))
    return f"{n} {k}\n"


def inputs():
    return _gen()
