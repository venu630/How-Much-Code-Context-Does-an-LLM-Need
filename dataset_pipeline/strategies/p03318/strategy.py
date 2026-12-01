# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "10\n",
    "1\n",
    "2\n",
    "9\n",
    "11\n",
    "18\n",
    "19\n",
    "50\n",
    "100\n",
    "130\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=130),
        st.sampled_from([1, 9, 10, 18, 19, 130]),
    ).map(lambda k: f"{k}\n")
