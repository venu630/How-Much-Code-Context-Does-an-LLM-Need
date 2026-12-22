# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "AtCoder Beginner Contest\n",
    "AtCoder Snuke Contest\n",
    "AtCoder X Contest\n",
    "AtCoder A Contest\n",
    "AtCoder Z" + "z" * 99 + " Contest\n",
    "AtCoder Q" + "a" * 50 + " Contest\n",
    "AtCoder Regular Contest\n",
]


@st.composite
def _gen(draw):
    first = draw(st.sampled_from(string.ascii_uppercase))
    n = draw(st.integers(min_value=0, max_value=99))
    rest = draw(st.text(alphabet=string.ascii_lowercase, min_size=n, max_size=n))
    return "AtCoder " + first + rest + " Contest\n"


def inputs():
    return _gen()
