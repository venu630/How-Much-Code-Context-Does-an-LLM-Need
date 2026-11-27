import hypothesis.strategies as st

EXAMPLES = [
    "1\n",
    "15\n",
    "13\n",
    "100000\n",
    "9\n",
    "10\n",
    "12\n",
    "99999\n",
    "500\n",
]

def inputs():
    k = st.one_of(
        st.integers(min_value=1, max_value=50),
        st.integers(min_value=1, max_value=100000),
        st.integers(min_value=99000, max_value=100000),
        st.sampled_from([1, 9, 10, 11, 12, 13, 100000]),
    )
    return k.map(lambda x: f"{x}\n")
