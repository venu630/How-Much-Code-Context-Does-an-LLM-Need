# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "4\nabcd\n",
    "3\nbaa\n",
    "5\nabcab\n",
    "1\nz\n",
    "26\nabcdefghijklmnopqrstuvwxyz\n",
    "200\n" + "a" * 200 + "\n",
    "200\n" + (string.ascii_lowercase * 8)[:200] + "\n",
    "2\naa\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.integers(min_value=1, max_value=26))
    alpha = string.ascii_lowercase[:k]
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return "%d\n%s\n" % (n, s)


def inputs():
    return _gen()
