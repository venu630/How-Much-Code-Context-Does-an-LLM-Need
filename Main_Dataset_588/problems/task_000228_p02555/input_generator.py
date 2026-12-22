import hypothesis.strategies as st

EXAMPLES = [
    "7\n",
    "2\n",
    "1729\n",
    "1\n",
    "3\n",
    "5\n",
    "6\n",
    "2000\n",
    "9\n",
    "1999\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=3, max_value=2000),
        st.integers(min_value=6, max_value=60),
        st.integers(min_value=1, max_value=8),
        st.integers(min_value=1900, max_value=2000),
    ).map(lambda s: f"{s}\n")
