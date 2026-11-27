# MASK_UNREACHABLE
import math
import hypothesis.strategies as st

try:
    import fractions as _fractions
    if not hasattr(_fractions, "gcd"):
        _fractions.gcd = math.gcd
except Exception:
    pass

EXAMPLES = [
    "6\n",
    "2\n",
    "11\n",
    "1\n",
    "1000000000\n",
    "10\n",
    "55\n",
    "56\n",
]


@st.composite
def _tri(draw):
    k = draw(st.integers(min_value=1, max_value=44720))
    d = draw(st.integers(min_value=-1, max_value=1))
    v = k * (k + 1) // 2 + d
    v = max(1, min(10**9, v))
    return v


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.integers(min_value=1, max_value=10**9),
        _tri(),
    ).map(lambda v: f"{v}\n")
