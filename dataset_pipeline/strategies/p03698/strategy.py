# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "uncopyrightable\n",
    "different\n",
    "no\n",
    "aa\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "zzzzzzzzzzzzzzzzzzzzzzzzzz\n",
    "abcdefghijklmnopqrstuvwxya\n",
    "ab\n",
]


@st.composite
def _distinct(draw):
    letters = draw(st.permutations(list(string.ascii_lowercase)))
    n = draw(st.integers(2, 26))
    return "".join(letters[:n])


@st.composite
def _dup(draw):
    n = draw(st.integers(2, 26))
    chars = draw(st.lists(st.sampled_from(string.ascii_lowercase), min_size=n - 1, max_size=n - 1))
    c = draw(st.sampled_from(chars) if chars else st.sampled_from(string.ascii_lowercase))
    pos = draw(st.integers(0, len(chars)))
    chars.insert(pos, c)
    if len(set(chars)) == len(chars):
        chars[0] = chars[-1]
    return "".join(chars)


def inputs():
    anyst = st.text(alphabet=string.ascii_lowercase, min_size=2, max_size=26)
    return st.one_of(_distinct(), _dup(), anyst).map(lambda s: s + "\n")
