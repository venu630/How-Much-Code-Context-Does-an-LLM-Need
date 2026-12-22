import hypothesis.strategies as st

EXAMPLES = [
    "10\n",
    "50\n",
    "81\n",
    "1\n",
    "100\n",
    "9\n",
    "82\n",
    "11\n",
    "64\n",
    "72\n",
]


def inputs():
    products = sorted({a * b for a in range(1, 10) for b in range(1, 10)})
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.integers(min_value=10, max_value=81),
        st.sampled_from(products),
        st.sampled_from([1, 9, 10, 11, 13, 81, 82, 100]),
    ).map(lambda n: f"{n}\n")
