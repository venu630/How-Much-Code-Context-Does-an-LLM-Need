# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "1 6\n",
    "12345 678901\n",
    "1 1\n",
    "1000000000000 1000000000000\n",
    "1 1000000000000\n",
    "1000000000000 1\n",
    "5 10\n",
    "5 11\n",
    "3 13\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 20))
        m = draw(st.integers(1, 100))
    elif mode == 1:
        n = draw(st.integers(1, MAXV))
        m = draw(st.integers(1, MAXV))
    elif mode == 2:
        n = draw(st.integers(1, MAXV // 2))
        m = min(MAXV, max(1, 2 * n + draw(st.integers(-3, 3))))
    else:
        n = draw(st.sampled_from([1, 2, MAXV, MAXV - 1]))
        m = draw(st.sampled_from([1, 2, 3, 4, MAXV, MAXV - 1]))
    return f"{n} {m}\n"


def inputs():
    return _pair()
