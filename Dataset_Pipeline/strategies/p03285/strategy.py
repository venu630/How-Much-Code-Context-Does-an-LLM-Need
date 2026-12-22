# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "11\n",
    "40\n",
    "3\n",
    "1\n",
    "100\n",
    "17\n",
    "18\n",
    "4\n",
    "7\n",
    "13\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 17, 18, 99, 100]),
    ).map(lambda n: f"{n}\n")
