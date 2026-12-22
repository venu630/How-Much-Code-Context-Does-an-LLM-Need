# MASK_UNREACHABLE
from hypothesis import strategies as st


def _digit_sum(n):
    return sum(int(c) for c in str(n))


EXAMPLES = [
    "12\n",
    "101\n",
    "999999999\n",
    "1\n",
    "1000000000\n",
    "11\n",
    "18\n",
    "999999998\n",
]


def inputs():
    general = st.integers(min_value=1, max_value=10**9)
    small = st.one_of(
        st.integers(min_value=1, max_value=200),
        st.sampled_from([1, 9, 10, 99, 100, 10**9, 10**9 - 1, 10**8]),
    )
    harshad = st.builds(
        lambda k, s: k * s,
        st.integers(min_value=1, max_value=10**7),
        st.integers(min_value=1, max_value=81),
    ).filter(lambda n: 1 <= n <= 10**9 and n % _digit_sum(n) == 0)
    return st.one_of(general, small, harshad).map(lambda n: "%d\n" % n)
