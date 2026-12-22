# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10\n",
    "50\n",
    "10000000019\n",
    "2\n",
    "4\n",
    "1000000000000\n",
    "999999999989\n",
    "999999000001\n",
]


@st.composite
def _n(draw):
    kind = draw(st.integers(0, 5))
    if kind == 0:
        n = draw(st.integers(2, 1000))
    elif kind == 1:
        k = draw(st.integers(2, 10**6))
        n = k * k
    elif kind == 2:
        a = draw(st.integers(1, 10**6))
        b = draw(st.integers(1, 10**12 // a))
        n = a * b
    elif kind == 3:
        n = draw(st.integers(2, 10**12))
    elif kind == 4:
        n = draw(st.sampled_from([2, 3, 999999999989, 10000000019, 999999000001,
                                  10**12, 2**39, 999983 * 999979]))
    else:
        e = draw(st.integers(1, 39))
        n = 2 ** e
    n = max(2, min(n, 10**12))
    return f"{n}\n"


def inputs():
    return _n()
