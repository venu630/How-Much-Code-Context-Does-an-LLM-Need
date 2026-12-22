# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "8\n",
    "1\n",
    "2\n",
    "3\n",
    "1000000000000\n",
    "999999999989\n",
    "720720\n",
    "999999000001\n",
    "36\n",
    "97\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=1000)
    mid = st.integers(min_value=1, max_value=10**7)
    big = st.integers(min_value=1, max_value=10**12)
    squares = st.integers(min_value=1, max_value=10**6).map(lambda x: x * x)
    nm = st.tuples(st.integers(min_value=1, max_value=10**6), st.integers(min_value=1, max_value=10**6)).map(
        lambda t: t[0] * t[1]
    )
    edge = st.sampled_from([1, 2, 3, 4, 6, 8, 10**12, 10**12 - 1])
    return st.one_of(small, mid, big, squares, nm, edge).map(lambda n: f"{n}\n")
