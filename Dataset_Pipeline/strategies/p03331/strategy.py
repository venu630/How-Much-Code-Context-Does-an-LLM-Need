import hypothesis.strategies as st

EXAMPLES = [
    "15\n",
    "100000\n",
    "2\n",
    "3\n",
    "10\n",
    "99999\n",
    "11\n",
    "1000\n",
    "54321\n",
]


def inputs():
    special = st.sampled_from(
        [2, 3, 4, 9, 10, 11, 19, 20, 99, 100, 101, 1000, 9999, 10000, 10001, 99999, 100000]
    )
    small = st.integers(min_value=2, max_value=200)
    powers = st.integers(min_value=1, max_value=5).map(lambda k: 10 ** k)
    anyv = st.integers(min_value=2, max_value=100000)
    n = st.one_of(special, small, powers, anyv)
    return n.map(lambda x: f"{x}\n")
