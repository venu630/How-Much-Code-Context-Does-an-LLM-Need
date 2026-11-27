# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "ASSA\n",
    "STOP\n",
    "FFEE\n",
    "FREE\n",
    "AAAA\n",
    "ABAB\n",
    "AAAB\n",
    "ZZAZ\n",
    "ABCD\n",
    "ZAAZ\n",
]

letters = st.sampled_from(string.ascii_uppercase)


@st.composite
def _yes_case(draw):
    a = draw(letters)
    b = draw(letters.filter(lambda x: x != a))
    perm = draw(st.permutations([a, a, b, b]))
    return "".join(perm) + "\n"


@st.composite
def _random_case(draw):
    s = draw(st.lists(letters, min_size=4, max_size=4))
    return "".join(s) + "\n"


@st.composite
def _same_case(draw):
    a = draw(letters)
    return a * 4 + "\n"


def inputs():
    return st.one_of(_yes_case(), _random_case(), _same_case())
