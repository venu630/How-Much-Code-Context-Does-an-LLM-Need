# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "2 3 3\n",
    "500000000000 500000000000 1000000000000\n",
    "0 0 0\n",
    "0 0 1000000000000\n",
    "1000000000000 1000000000000 1000000000000\n",
    "5 0 5\n",
    "5 10 15\n",
    "5 10 14\n",
    "0 7 3\n",
    "1000000000000 1000000000000 0\n",
]


@st.composite
def _gen(draw):
    val = st.one_of(
        st.integers(0, 10),
        st.integers(0, MAXV),
        st.sampled_from([0, 1, MAXV, MAXV - 1, MAXV // 2]),
    )
    a = draw(val)
    b = draw(val)
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = draw(st.integers(0, min(a, MAXV)))
    elif mode == 1:
        hi = min(a + b, MAXV)
        lo = min(a, hi)
        k = draw(st.integers(lo, hi))
    elif mode == 2:
        lo = min(a + b, MAXV)
        k = draw(st.integers(lo, MAXV))
    else:
        k = draw(val)
    return f"{a} {b} {k}\n"


def inputs():
    return _gen()
