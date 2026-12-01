from hypothesis import strategies as st

EXAMPLES = [
    "20\n",
    "1\n",
    "3\n",
    "4\n",
    "6\n",
    "11\n",
    "100\n",
    "2000\n",
    "3000\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=4, max_value=200),
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=200, max_value=3000),
    ).map(lambda n: f"{n}\n")
