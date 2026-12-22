# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "atcoderregularcontest\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "fajsonlslfepbjtsaayxbymeskptcumtwrmkkinjxnnucagfrg\n",
    "a\n",
    "z\n",
    "abcdefghijklmnopqrstuvwxy\n",
    "zyxwvutsrqponmlkjihgfedcbazyxwvutsrqponmlkjihgfedcba\n",
    "b" * 200 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        letters = string.ascii_lowercase
    else:
        sub = draw(st.lists(st.sampled_from(string.ascii_lowercase), min_size=1, max_size=26, unique=True))
        letters = "".join(sub)
    if mode == 3:
        perm = draw(st.permutations(list(string.ascii_lowercase)))
        extra = draw(st.text(alphabet=letters, min_size=0, max_size=100))
        s = "".join(perm) + extra
    else:
        s = draw(st.text(alphabet=letters, min_size=1, max_size=200))
    return s + "\n"


def inputs():
    return _gen()
