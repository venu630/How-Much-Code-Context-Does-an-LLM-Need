from hypothesis import strategies as st

EXAMPLES = [
    "-9\n",
    "123456789\n",
    "0\n",
    "1\n",
    "-1\n",
    "1000000000\n",
    "-1000000000\n",
    "2\n",
    "-2\n",
    "-536870912\n",
]


def inputs():
    # Draw N from a mix of tiny values, signed powers of two (and their
    # neighbours), the extreme bounds, and arbitrary values in range.
    pow_based = st.builds(
        lambda k, s, d: max(-10**9, min(10**9, s * (2 ** k) + d)),
        st.integers(0, 29),
        st.sampled_from([1, -1]),
        st.integers(-1, 1),
    )
    n = st.one_of(
        st.integers(-20, 20),
        st.integers(-10**9, 10**9),
        st.sampled_from([-10**9, 10**9, 10**9 - 1, -10**9 + 1]),
        pow_based,
    )
    return n.map(lambda x: f"{x}\n")
