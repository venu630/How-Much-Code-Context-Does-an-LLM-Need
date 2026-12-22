# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "sippuu\n",
    "iphone\n",
    "coffee\n",
    "aaaaaa\n",
    "zzzzzz\n",
    "abccdd\n",
    "abccde\n",
    "abcdee\n",
]

letters = st.sampled_from(string.ascii_lowercase)


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    a = draw(letters)
    b = draw(letters)
    c = draw(letters)
    e = draw(letters)
    if mode == 0:
        s = a + b + c + c + e + e
    elif mode == 1:
        s = a + b + c + c + e + draw(letters)
    elif mode == 2:
        s = a + b + c + draw(letters) + e + e
    else:
        s = "".join(draw(st.lists(letters, min_size=6, max_size=6)))
    return s + "\n"


def inputs():
    return _gen()
