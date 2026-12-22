# MASK_UNREACHABLE
# The region of interest (lines 136-149) is inside eratosthenes(), which the
# main code never calls; the program only reads n and prints (n-1)*n//2.
# The ImportError in validation comes from the reference program's own
# `from fractions import gcd`, which is missing on Python 3.9+. It fails before
# any input is read, so no input format change can fix it. The inputs below
# match the required format exactly: one integer N per line, 1 <= N <= 1e9.
from hypothesis import strategies as st

EXAMPLES = [
    "2\n",
    "13\n",
    "1\n",
    "3\n",
    "1000000000\n",
    "999999999\n",
    "100000\n",
    "4\n",
    "1000000\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([1, 2, 10**9, 10**9 - 1]),
    ).map(lambda n: f"{n}\n")
