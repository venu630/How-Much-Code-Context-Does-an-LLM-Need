# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7 5 1\n",
    "2 2 1\n",
    "1 100 97\n",
    "40 98 58\n",
    "77 42 36\n",
    "1 1 0\n",
    "100 100 0\n",
    "100 100 99\n",
    "50 100 1\n",
    "99 100 1\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 50, 99, 100])))
    b = draw(st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 99, 100])))
    c = draw(st.integers(0, b - 1))
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
