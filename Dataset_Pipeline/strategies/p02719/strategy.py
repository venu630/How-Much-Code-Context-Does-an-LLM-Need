# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**18

EXAMPLES = [
    "7 4\n",
    "2 6\n",
    "1000000000000000000 1\n",
    "0 1\n",
    "0 1000000000000000000\n",
    "1000000000000000000 1000000000000000000\n",
    "999999999999999999 1000000000000000000\n",
    "500000000000000000 1000000000000000000\n",
    "5 10\n",
    "13 5\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        n = draw(st.integers(0, 20))
        k = draw(st.integers(1, 20))
    elif mode == 1:
        n = draw(st.integers(0, MAXV))
        k = draw(st.integers(1, MAXV))
    elif mode == 2:
        k = draw(st.integers(1, 10**9))
        m = draw(st.integers(0, MAXV // k))
        n = m * k
    elif mode == 3:
        k = draw(st.integers(1, 10**9))
        m = draw(st.integers(0, (MAXV - k) // k))
        r = k // 2 + draw(st.integers(-1, 1))
        r = max(0, min(k - 1, r))
        n = m * k + r
    else:
        n = draw(st.sampled_from([0, 1, MAXV, MAXV - 1]))
        k = draw(st.sampled_from([1, 2, MAXV, MAXV - 1, 3]))
    return f"{n} {k}\n"


def inputs():
    return _pair()
