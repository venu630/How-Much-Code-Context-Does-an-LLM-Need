# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "ATCODER\n",
    "HATAGAYA\n",
    "SHINJUKU\n",
    "A\n",
    "Z\n",
    "ACGTACGTAC\n",
    "ZZZZZZZZZZ\n",
    "ACGTZACGTA\n",
    "BACGTACGTA\n",
    "ACGTACGTAB\n",
]

_acgt = st.sampled_from("ACGT")
_any = st.sampled_from(string.ascii_uppercase)


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 10))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        chars = draw(st.lists(_any, min_size=n, max_size=n))
    elif mode == 1:
        chars = draw(st.lists(st.one_of(_acgt, _acgt, _acgt, _any), min_size=n, max_size=n))
    else:
        chars = draw(st.lists(_acgt, min_size=n, max_size=n))
    return "".join(chars) + "\n"


def inputs():
    return _gen()
