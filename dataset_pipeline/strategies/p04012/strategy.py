# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "abaccaba\n",
    "hthth\n",
    "a\n",
    "aa\n",
    "a" * 100 + "\n",
    "z" * 99 + "\n",
    "abcdefghijklmnopqrstuvwxyz" * 2 + "\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "zz" * 49 + "y\n",
]

letters = st.sampled_from(string.ascii_lowercase)


@st.composite
def _beautiful(draw):
    half = draw(st.lists(letters, min_size=1, max_size=50))
    chars = half + half
    perm = draw(st.permutations(chars))
    return "".join(perm) + "\n"


@st.composite
def _any(draw):
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "abc", "z"]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=100))
    return s + "\n"


def inputs():
    return st.one_of(_beautiful(), _any())
