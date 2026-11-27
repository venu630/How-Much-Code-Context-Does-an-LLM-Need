# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 1 3\n",
    "1000000000 141421 173205\n",
    "2 1 2\n",
    "3 1 2\n",
    "3 2 3\n",
    "1000000000 199999 200000\n",
    "200000 1 200000\n",
    "1000000006 1 2\n",
    "1000000000 1 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(2, 20),
        st.integers(2, 10**9),
        st.sampled_from([10**9, 10**9 - 1, 200000, 2]),
    ))
    hi = min(n, 200000)
    b = draw(st.one_of(st.integers(2, min(hi, 50)), st.integers(2, hi)))
    a = draw(st.integers(1, b - 1))
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
