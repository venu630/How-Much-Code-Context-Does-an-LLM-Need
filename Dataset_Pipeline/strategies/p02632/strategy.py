# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "5\noof\n",
    "37564\nwhydidyoudesertme\n",
    "1\na\n",
    "1\nz\n",
    "2\nab\n",
    "1000\n" + "a" * 200 + "\n",
    "3\n" + "abcdefghijklmnopqrstuvwxyz" + "\n",
    "2000\nzzzzzz\n",
]


@st.composite
def _gen(draw):
    k = draw(st.one_of(st.integers(min_value=1, max_value=10),
                       st.integers(min_value=1, max_value=3000)))
    s = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=200))
    return f"{k}\n{s}\n"


def inputs():
    return _gen()
