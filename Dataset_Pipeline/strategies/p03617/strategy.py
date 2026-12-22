# MASK_UNREACHABLE
# Note: the reference program does `from fractions import gcd`, which raises
# ImportError on Python 3.9+ before any input is read. No stdin content can
# change that, so this generator only aims to produce valid inputs.
# The region of interest (lines 92-102) is inside dijkstra_heap, which the
# main code never calls, so it is unreachable for any input.
from hypothesis import strategies as st

EXAMPLES = [
    "20 30 70 90\n3\n",
    "10000 1000 100 10\n1\n",
    "10 100 1000 10000\n1\n",
    "12345678 87654321 12345678 87654321\n123456789\n",
    "1 1 1 1\n1\n",
    "100000000 100000000 100000000 100000000\n1000000000\n",
    "1 100000000 100000000 100000000\n1000000000\n",
    "100000000 100000000 100000000 1\n999999999\n",
    "5 9 20 35\n2\n",
]


@st.composite
def _gen(draw):
    price = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=10**8),
        st.sampled_from([1, 10**8, 10**8 - 1]),
    )
    q = draw(price)
    h = draw(price)
    s = draw(price)
    d = draw(price)
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([1, 2, 3, 10**9, 10**9 - 1]),
    ))
    return f"{q} {h} {s} {d}\n{n}\n"


def inputs():
    return _gen()
