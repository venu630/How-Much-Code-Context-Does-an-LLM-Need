# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "1 6\n",
    "12345 678901\n",
    "1 1\n",
    "1 2\n",
    "1000000000000 1000000000000\n",
    "1 1000000000000\n",
    "1000000000000 1\n",
    "3 5\n",
    "500000000000 1000000000000\n",
    "7 3\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        # small values
        n = draw(st.integers(min_value=1, max_value=20))
        m = draw(st.integers(min_value=1, max_value=100))
    elif mode == 1:
        # full range
        n = draw(st.integers(min_value=1, max_value=MAXV))
        m = draw(st.integers(min_value=1, max_value=MAXV))
    elif mode == 2:
        # 2n <= m regime
        n = draw(st.integers(min_value=1, max_value=MAXV // 2))
        m = draw(st.integers(min_value=2 * n, max_value=MAXV))
    elif mode == 3:
        # n <= m < 2n regime
        n = draw(st.integers(min_value=1, max_value=MAXV))
        hi = min(2 * n - 1, MAXV)
        m = draw(st.integers(min_value=n, max_value=hi))
    else:
        # boundary values
        vals = [1, 2, 3, 4, MAXV - 1, MAXV, MAXV // 2, MAXV // 2 + 1]
        n = draw(st.sampled_from(vals))
        m = draw(st.sampled_from(vals))
    return f"{n} {m}\n"


def inputs():
    return _pair()
