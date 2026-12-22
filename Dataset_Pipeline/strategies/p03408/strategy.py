# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "3\napple\norange\napple\n1\ngrape\n",
    "3\napple\norange\napple\n5\napple\napple\napple\napple\napple\n",
    "1\nvoldemort\n10\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\n",
    "6\nred\nred\nblue\nyellow\nyellow\nred\n5\nred\nred\nyellow\ngreen\nblue\n",
    "1\na\n1\na\n",
    "1\nzzzzzzzzzz\n1\na\n",
    "100\n" + "a\n" * 100 + "100\n" + "b\n" * 100,
    "100\n" + "abc\n" * 100 + "100\n" + "abc\n" * 100,
]

_word = st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=10)


@st.composite
def _gen(draw):
    pool = draw(st.lists(_word, min_size=1, max_size=draw(st.integers(1, 15))))
    if draw(st.booleans()):
        pick = st.sampled_from(pool)
    else:
        pick = st.one_of(st.sampled_from(pool), _word)
    n = draw(st.integers(1, 100))
    m = draw(st.integers(1, 100))
    s = [draw(pick) for _ in range(n)]
    t = [draw(pick) for _ in range(m)]
    return "\n".join([str(n)] + s + [str(m)] + t) + "\n"


def inputs():
    return _gen()
