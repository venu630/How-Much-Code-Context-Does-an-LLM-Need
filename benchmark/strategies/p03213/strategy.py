from hypothesis import strategies as st

# The region (counting prime exponents of N!) is reached for every N >= 2.
# N = 1 is kept as the boundary case where the loop body never runs.
EXAMPLES = [
    "1\n",
    "2\n",
    "9\n",
    "10\n",
    "25\n",
    "50\n",
    "74\n",
    "78\n",
    "99\n",
    "100\n",
]


def inputs():
    # Mostly N >= 2 (region executed); sometimes the full range including N = 1.
    # Interesting thresholds: exponent of 2 reaches 74 at N = 78.
    n_strat = st.one_of(
        st.integers(min_value=2, max_value=100),
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 2, 3, 4, 9, 10, 25, 26, 32, 50, 74, 76, 77, 78, 80, 100]),
    )
    return n_strat.map(lambda n: f"{n}\n")
