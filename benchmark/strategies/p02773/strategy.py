# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "7\nbeat\nvet\nbeet\nbed\nvet\nbet\nbeet\n",
    "8\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\n",
    "7\nbass\nbass\nkick\nkick\nbass\nkick\nkick\n",
    "4\nushi\ntapu\nnichia\nkun\n",
    "1\na\n",
    "3\nzzzzzzzzzz\na\nzzzzzzzzzz\n",
    "2\nb\na\n",
    "200\n" + "".join(("ab\n" if i % 2 == 0 else "aa\n") for i in range(200)),
    "5\nabcdefghij\nabcdefghij\nz\nz\nm\n",
]

_word = st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=10)


@st.composite
def _gen(draw):
    pool = draw(st.lists(_word, min_size=1, max_size=30, unique=True))
    n = draw(st.integers(min_value=1, max_value=200))
    votes = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    return str(n) + "\n" + "".join(v + "\n" for v in votes)


def inputs():
    return _gen()
