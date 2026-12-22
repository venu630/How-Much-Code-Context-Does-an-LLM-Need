# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1234567876\n",
    "35753\n",
    "1111111111\n",
    "1111\n",
    "9999\n",
    "7531\n",
    "1753\n",
    "9999999999\n",
    "7547527547\n",
]

DIG = "123456789"


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=10))
    s = list(draw(st.text(alphabet=DIG, min_size=n, max_size=n)))
    if draw(st.booleans()):
        pat = draw(st.sampled_from(["753", "752", "754", "743", "763", "799", "711"]))
        p = draw(st.integers(min_value=0, max_value=n - 3))
        s[p:p + 3] = list(pat)
    return "".join(s) + "\n"


def inputs():
    return _gen()
