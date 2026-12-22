import hypothesis.strategies as st

EXAMPLES = [
    "4\n",
    "1\n",
    "2\n",
    "100\n",
    "997\n",
    "1024\n",
    "5040\n",
    "12345\n",
    "20000\n",
]


def inputs():
    small = st.integers(min_value=2, max_value=50)
    medium = st.integers(min_value=2, max_value=2000)
    large = st.integers(min_value=2000, max_value=20000)
    one = st.just(1)
    n = st.one_of(small, small, medium, medium, large, one)
    return n.map(lambda v: f"{v}\n")
