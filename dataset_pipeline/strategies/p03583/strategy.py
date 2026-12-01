import hypothesis.strategies as st

EXAMPLES = [
    "2\n",
    "3\n",
    "4\n",
    "5\n",
    "29\n",
    "37\n",
    "79\n",
    "1000\n",
    "999\n",
    "53\n",
]


def inputs():
    even = st.integers(min_value=1, max_value=500).map(lambda k: 2 * k)
    mult3 = st.integers(min_value=1, max_value=333).map(lambda k: 3 * k)
    m43 = st.integers(min_value=0, max_value=19).map(lambda m: 4 * m + 3)
    small_odd = st.integers(min_value=1, max_value=29).map(lambda k: 2 * k + 1)
    small = st.integers(min_value=2, max_value=12)
    n = st.one_of(small, even, mult3, m43, small_odd)
    return n.map(lambda x: f"{x}\n")
