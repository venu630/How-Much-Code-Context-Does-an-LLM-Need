# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "QWERTYASDFZXCV\n",
    "ZABCZ\n",
    "HASFJGHOGAKZZFEGA\n",
    "AZ\n",
    "AAZZ\n",
    "ZZZAZAAA\n",
    "A" + "B" * 150 + "Z\n",
    "ZA" * 100 + "Z\n",
]


@st.composite
def _gen(draw):
    letters = string.ascii_uppercase
    alpha = draw(st.sampled_from([letters, "AZ", "AZB", "ABCXYZ"]))
    pre = draw(st.text(alphabet=alpha, max_size=80))
    mid = draw(st.text(alphabet=alpha, max_size=80))
    post = draw(st.text(alphabet=alpha, max_size=80))
    return pre + "A" + mid + "Z" + post + "\n"


def inputs():
    return _gen()
