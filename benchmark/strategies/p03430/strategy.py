# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "abcabcabc\n1\n",
    "atcodergrandcontest\n3\n",
    "a\n0\n",
    "a\n1\n",
    "ab\n0\n",
    "ab\n2\n",
    "aaaaaaaaaa\n0\n",
    "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz\n5\n",
    "zyxwvutsrqponmlkjihgfedcba\n26\n",
]


@st.composite
def _gen(draw):
    alpha_size = draw(st.integers(min_value=1, max_value=26))
    alphabet = string.ascii_lowercase[:alpha_size]
    n = draw(st.integers(min_value=1, max_value=60))
    s = draw(st.text(alphabet=alphabet, min_size=n, max_size=n))
    k = draw(st.one_of(
        st.integers(min_value=0, max_value=n),
        st.just(0),
        st.just(n),
        st.integers(min_value=0, max_value=min(n, 5)),
    ))
    return f"{s}\n{k}\n"


def inputs():
    return _gen()
