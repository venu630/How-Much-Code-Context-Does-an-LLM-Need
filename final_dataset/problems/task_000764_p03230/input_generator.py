import math
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "4\n",
    "1\n",
    "2\n",
    "6\n",
    "10\n",
    "99681\n",
    "100000\n",
    "5050\n",
    "99680\n",
]


def inputs():
    # Triangular N = a*(a+1)/2 makes the program print a construction via myoutput.
    triangular = st.integers(min_value=1, max_value=446).map(lambda a: a * (a + 1) // 2)
    small_tri = st.integers(min_value=1, max_value=30).map(lambda a: a * (a + 1) // 2)
    # Values one off from a triangular number, which give "No".
    near = st.integers(min_value=2, max_value=446).flatmap(
        lambda a: st.sampled_from([a * (a + 1) // 2 - 1, a * (a + 1) // 2 + 1])
    ).filter(lambda x: 1 <= x <= 100000)
    anyn = st.integers(min_value=1, max_value=100000)
    small = st.integers(min_value=1, max_value=50)
    return st.one_of(
        triangular, triangular, small_tri, small_tri, near, anyn, small
    ).map(lambda n: f"{n}\n")
