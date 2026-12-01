from hypothesis import strategies as st

EXAMPLES = [
    "1\n",
    "3\n",
    "6\n",
    "7\n",
    "49\n",
    "1000\n",
    "961\n",
    "2\n",
    "500\n",
]

def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=7, max_value=1000),
        st.integers(min_value=950, max_value=1000),
        st.sampled_from([1, 2, 5, 6, 7, 49, 961, 1000]),
    ).map(lambda n: f"{n}\n")
