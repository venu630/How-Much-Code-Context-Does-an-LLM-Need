import hypothesis.strategies as st

EXAMPLES = [
    "3\n",
    "6\n",
    "1000\n",
    "1\n",
    "2\n",
    "4\n",
    "5\n",
    "997\n",
    "100\n",
]

def inputs():
    return st.one_of(
        st.integers(min_value=2, max_value=1000),
        st.integers(min_value=2, max_value=20),
        st.sampled_from([1, 4, 999, 1000]),
    ).map(lambda n: f"{n}\n")
