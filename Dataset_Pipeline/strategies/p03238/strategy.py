# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n",
    "2\n3\n5\n",
    "2\n1\n1\n",
    "2\n9\n9\n",
    "2\n1\n9\n",
    "2\n9\n1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.sampled_from([1, 2]))
    if n == 1:
        return "1\n"
    a = draw(st.integers(min_value=1, max_value=9))
    b = draw(st.integers(min_value=1, max_value=9))
    return "2\n%d\n%d\n" % (a, b)


def inputs():
    return _gen()
