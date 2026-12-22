import hypothesis.strategies as st

EXAMPLES = [
    "101\n",
    "2\n",
    "999983\n",
    "1\n",
    "7\n",
    "3\n",
    "1000000\n",
    "999999\n",
    "49\n",
    "999997\n",
]


def _fix(k):
    if k % 2 == 1 and k % 5 == 0:
        k += 2
    if k > 10**6:
        k = 999997
    if k < 1:
        k = 1
    return k


def inputs():
    small = st.integers(min_value=1, max_value=100)
    medium = st.integers(min_value=1, max_value=10000)
    large = st.integers(min_value=900000, max_value=10**6)
    anyk = st.integers(min_value=1, max_value=10**6)
    odd = st.integers(min_value=0, max_value=499999).map(lambda x: 2 * x + 1)
    base = st.one_of(small, medium, large, anyk, odd, odd, st.sampled_from([1, 3, 7, 9, 11, 13, 101, 999983, 999999, 2, 1000000]))
    return base.map(_fix).map(lambda k: f"{k}\n")
