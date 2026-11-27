from hypothesis import strategies as st

EXAMPLES = [
    "105\n",
    "7\n",
    "1\n",
    "2\n",
    "3\n",
    "200\n",
    "104\n",
    "135\n",
    "189\n",
    "199\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=3, max_value=200),
        st.integers(min_value=3, max_value=200),
        st.sampled_from([1, 2, 3, 104, 105, 134, 135, 164, 165, 188, 189, 195, 200]),
        st.integers(min_value=1, max_value=200),
    ).map(lambda n: f"{n}\n")
