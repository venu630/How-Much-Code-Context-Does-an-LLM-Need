# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "oder atc\n",
    "humu humu\n",
    "a b\n",
    "a a\n",
    "z " + "y" * 100 + "\n",
    "x" * 100 + " " + "w" * 100 + "\n",
    string.ascii_lowercase * 3 + "ab " + "q\n",
    "abcdefghij zyxwvutsrq\n",
]


@st.composite
def _word(draw):
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "a", "xyz"]))
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100), st.sampled_from([1, 100])))
    return "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))


@st.composite
def _gen(draw):
    s = draw(_word())
    if draw(st.integers(0, 4)) == 0:
        t = s
    else:
        t = draw(_word())
    return s + " " + t + "\n"


def inputs():
    return _gen()
