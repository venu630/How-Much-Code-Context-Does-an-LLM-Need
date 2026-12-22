# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "atcoder beginner contest\n",
    "resident register number\n",
    "k nearest neighbor\n",
    "async layered coding\n",
    "a b c\n",
    "z z z\n",
    "abcdefghij klmnopqrst uvwxyzabcd\n",
    "zzzzzzzzzz aaaaaaaaaa mmmmmmmmmm\n",
]

_word = st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=10)


@st.composite
def _gen(draw):
    words = [draw(_word) for _ in range(3)]
    return " ".join(words) + "\n"


def inputs():
    return _gen()
