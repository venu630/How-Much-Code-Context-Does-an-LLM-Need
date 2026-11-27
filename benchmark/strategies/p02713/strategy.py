from hypothesis import strategies as st

EXAMPLES = [
    "2\n",
    "1\n",
    "3\n",
    "10\n",
    "50\n",
    "100\n",
    "200\n",
    "7\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=60),
        st.integers(min_value=1, max_value=200),
        st.sampled_from([1, 2, 199, 200]),
    ).map(lambda k: f"{k}\n")
