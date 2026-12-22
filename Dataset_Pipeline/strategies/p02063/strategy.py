# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 6\n",
    "2 1000000000\n",
    "2 3\n",
    "3 4\n",
    "100000 1000000000\n",
    "100000 100001\n",
    "5 7\n",
    "10 25\n",
    "99999 199998\n",
    "7 1000000000\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # small A and B
        a = draw(st.integers(2, 30))
        b = draw(st.integers(a + 1, a + 60))
    elif mode == 1:
        # B as a multiple of A, possibly plus a small offset
        a = draw(st.integers(2, 1000))
        k = draw(st.integers(1, 50))
        off = draw(st.integers(0, a - 1))
        b = max(a + 1, a * k + off)
    elif mode == 2:
        # large values near the limits
        a = draw(st.integers(2, 100000))
        b = draw(st.integers(a + 1, 10**9))
    else:
        # boundary A, B close to A or at the limit
        a = draw(st.sampled_from([2, 3, 99999, 100000]))
        b = draw(st.sampled_from([a + 1, a + 2, 2 * a, 2 * a - 1, 10**9]))
        if b <= a:
            b = a + 1
    return f"{a} {b}\n"


def inputs():
    return _pair()
