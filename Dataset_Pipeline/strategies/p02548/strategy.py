# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "2\n",
    "100\n",
    "1000000\n",
    "100000\n",
    "500000\n",
    "100001\n",
    "500001\n",
    "17\n",
    "10000\n",
]


def inputs():
    small = st.integers(min_value=2, max_value=20000)
    tiny = st.integers(min_value=2, max_value=50)
    near_1e5 = st.integers(min_value=100000, max_value=104000)
    near_5e5 = st.integers(min_value=500000, max_value=502500)
    top = st.just(10**6)
    return st.one_of(tiny, small, near_1e5, near_5e5, top).map(lambda n: f"{n}\n")
