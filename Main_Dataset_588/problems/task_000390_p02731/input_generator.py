import hypothesis.strategies as st

EXAMPLES = [
    "3\n",
    "999\n",
    "1\n",
    "2\n",
    "1000\n",
    "4\n",
    "6\n",
    "500\n",
]

def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=1000),
        st.sampled_from([1, 2, 3, 4, 5, 6, 7, 999, 1000, 998, 300]),
        st.integers(min_value=1, max_value=333).map(lambda x: 3 * x),
    ).map(lambda v: f"{v}\n")
