from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "4\n",
    "5\n",
    "10\n",
    "50\n",
    "99\n",
    "100\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=3, max_value=6),
        st.integers(min_value=3, max_value=100),
        st.sampled_from([3, 4, 99, 100]),
    ).map(lambda n: f"{n}\n")
