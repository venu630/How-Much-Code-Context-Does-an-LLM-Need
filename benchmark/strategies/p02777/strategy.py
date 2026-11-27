# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "red blue\n3 4\nred\n",
    "red blue\n5 5\nblue\n",
    "a b\n1 1\na\n",
    "a b\n1 1\nb\n",
    "abcdefghij abcdefghik\n10 10\nabcdefghik\n",
    "zzzzzzzzzz z\n10 1\nzzzzzzzzzz\n",
    "ab ba\n1 10\nba\n",
]

_word = st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=10)


@st.composite
def _gen(draw):
    s = draw(_word)
    t = draw(_word.filter(lambda x: x != s))
    a = draw(st.integers(1, 10))
    b = draw(st.integers(1, 10))
    u = draw(st.sampled_from([s, t]))
    return f"{s} {t}\n{a} {b}\n{u}\n"


def inputs():
    return _gen()
