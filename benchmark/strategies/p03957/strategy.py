# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "CODEFESTIVAL\n",
    "FESTIVALCODE\n",
    "CF\n",
    "FCF\n",
    "FC\n",
    "AA\n",
    "CC\n",
    "FF\n",
    "C" + "A" * 98 + "F\n",
    "F" * 50 + "C" * 50 + "\n",
]


@st.composite
def _biased(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    alpha = draw(st.sampled_from(["CF", "CFA", "CFXYZ", string.ascii_uppercase]))
    chars = draw(st.lists(st.sampled_from(list(alpha)), min_size=n, max_size=n))
    return "".join(chars) + "\n"


@st.composite
def _short(draw):
    n = draw(st.integers(min_value=2, max_value=6))
    chars = draw(st.lists(st.sampled_from(list("CFAZ")), min_size=n, max_size=n))
    return "".join(chars) + "\n"


def inputs():
    return st.one_of(_biased(), _short())
