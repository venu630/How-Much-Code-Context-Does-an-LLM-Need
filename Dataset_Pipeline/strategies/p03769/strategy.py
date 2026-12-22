from hypothesis import strategies as st

MAXN = 10**12

EXAMPLES = [
    "7\n",
    "299\n",
    "1\n",
    "2\n",
    "3\n",
    "1000000000000\n",
    "999999999999\n",
    "1099511627775\n"[:0] + str(2**39 - 1) + "\n",
    "123456789\n",
    "4\n",
]


@st.composite
def _near_pow(draw):
    k = draw(st.integers(min_value=1, max_value=39))
    d = draw(st.integers(min_value=-1, max_value=1))
    v = 2**k + d
    return max(1, min(MAXN, v))


def inputs():
    small = st.integers(min_value=1, max_value=100)
    mid = st.integers(min_value=1, max_value=10**6)
    big = st.integers(min_value=1, max_value=MAXN)
    top = st.integers(min_value=MAXN - 1000, max_value=MAXN)
    n = st.one_of(small, mid, big, big, top, _near_pow())
    return n.map(lambda v: f"{v}\n")
