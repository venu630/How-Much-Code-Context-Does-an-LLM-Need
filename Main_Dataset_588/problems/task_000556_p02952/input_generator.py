import hypothesis.strategies as st

EXAMPLES = [
    "1\n",
    "9\n",
    "10\n",
    "11\n",
    "99\n",
    "136\n",
    "999\n",
    "1000\n",
    "10000\n",
    "100000\n",
]


def inputs():
    boundary = st.sampled_from(
        [1, 9, 10, 99, 100, 101, 999, 1000, 9999, 10000, 10001, 99999, 100000]
    )
    by_digit = st.one_of(
        st.integers(1, 9),
        st.integers(10, 99),
        st.integers(100, 999),
        st.integers(1000, 9999),
        st.integers(10000, 99999),
        st.just(100000),
    )
    anyn = st.integers(1, 100000)
    return st.one_of(boundary, by_digit, anyn).map(lambda n: f"{n}\n")
