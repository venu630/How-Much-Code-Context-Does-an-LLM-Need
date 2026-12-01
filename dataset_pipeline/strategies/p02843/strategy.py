# MASK_UNREACHABLE
# Note: the reference program's top-level `from fractions import gcd` fails on
# Python >= 3.9 regardless of the input; inputs below are valid for the problem.
from hypothesis import strategies as st

EXAMPLES = [
    "615\n",
    "217\n",
    "1\n",
    "100000\n",
    "100\n",
    "99\n",
    "105\n",
    "106\n",
    "1999\n",
    "2099\n",
]


@st.composite
def _near_hundred(draw):
    k = draw(st.integers(min_value=1, max_value=999))
    off = draw(st.integers(min_value=-3, max_value=6))
    x = k * 100 + off
    x = max(1, min(100000, x))
    return x


def inputs():
    x = st.one_of(
        st.integers(min_value=1, max_value=100000),
        st.integers(min_value=1, max_value=3000),
        _near_hundred(),
        st.sampled_from([1, 99, 100, 105, 106, 199, 200, 210, 211, 99999, 100000]),
    )
    return x.map(lambda v: "%d\n" % v)
