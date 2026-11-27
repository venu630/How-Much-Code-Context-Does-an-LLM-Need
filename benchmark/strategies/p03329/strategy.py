import hypothesis.strategies as st

EXAMPLES = [
    "127\n",
    "3\n",
    "44852\n",
    "1\n",
    "100000\n",
    "6\n",
    "9\n",
    "59049\n",
    "46656\n",
    "99999\n",
]

_special = [1, 2, 5, 6, 8, 9, 10, 35, 36, 80, 81, 215, 216, 728, 729, 1295, 1296,
            6560, 6561, 7775, 7776, 46655, 46656, 59048, 59049, 99999, 100000]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from(_special),
    ).map(lambda n: f"{n}\n")
