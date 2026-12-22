import hypothesis.strategies as st

EXAMPLES = [
    "2 3\n",
    "1 1\n",
    "7 8\n",
    "3 14\n",
    "500 500\n",
    "1 500\n",
    "500 1\n",
    "2 2\n",
    "250 499\n",
]


def inputs():
    val = st.one_of(
        st.integers(min_value=1, max_value=500),
        st.sampled_from([1, 2, 3, 499, 500]),
    )
    return st.tuples(val, val).map(lambda t: f"{t[0]} {t[1]}\n")
