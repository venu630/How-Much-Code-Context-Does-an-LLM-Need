# MASK_UNREACHABLE
# Note: the reference program fails at import time on Python >= 3.9 because
# `from fractions import gcd` no longer exists; this happens before any input
# is read, so it is independent of the generated inputs.
from hypothesis import strategies as st

EXAMPLES = [
    "3\n4\n",
    "19\n100\n",
    "10\n0\n",
    "1\n0\n",
    "1\n1\n",
    "100\n10000\n",
    "100\n0\n",
    "50\n1234\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.sampled_from([1, 2, 100]), st.integers(1, 100)))
    a = draw(st.one_of(st.sampled_from([0, n * n]), st.integers(0, n * n)))
    return f"{n}\n{a}\n"


def inputs():
    return _gen()
