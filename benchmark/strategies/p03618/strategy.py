# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "aatt\n",
    "xxxxxxxxxx\n",
    "abracadabra\n",
    "a\n",
    "ab\n",
    "zz\n",
    "a" * 200 + "\n",
    string.ascii_lowercase + "\n",
    ("abcab" * 40) + "\n",
]


@st.composite
def _gen(draw):
    alpha_choice = draw(st.sampled_from(["a", "ab", "abc", "xyz", string.ascii_lowercase]))
    n = draw(st.integers(min_value=1, max_value=200))
    s = draw(st.text(alphabet=alpha_choice, min_size=n, max_size=n))
    return s + "\n"


def inputs():
    return _gen()
