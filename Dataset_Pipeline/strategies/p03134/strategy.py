# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "02\n",
    "1210\n",
    "12001021211100201020\n",
    "0\n",
    "1\n",
    "2\n",
    "2" * 200 + "\n",
    "0" * 200 + "\n",
    "1" * 200 + "\n",
    ("012" * 66) + "\n",
]


@st.composite
def _gen(draw):
    alpha = draw(st.sampled_from(["012", "012", "012", "01", "02", "12", "0", "1", "2"]))
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    s = draw(st.lists(st.sampled_from(list(alpha)), min_size=n, max_size=n))
    return "".join(s) + "\n"


def inputs():
    return _gen()
