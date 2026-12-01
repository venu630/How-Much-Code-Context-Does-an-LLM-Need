import math
from hypothesis import strategies as st

EXAMPLES = [
    "4\n",
    "7\n",
    "1\n",
    "2\n",
    "3\n",
    "10000000\n",
    "9999999\n",
    "5050\n",
    "5051\n",
    "1000\n",
]


def _tri(k):
    return k * (k + 1) // 2


@st.composite
def _triangular(draw):
    k = draw(st.integers(min_value=1, max_value=4470))
    return _tri(k)


@st.composite
def _near_triangular(draw):
    k = draw(st.integers(min_value=1, max_value=4470))
    d = draw(st.integers(min_value=-3, max_value=3))
    n = _tri(k) + d
    return max(1, min(10**7, n))


def inputs():
    s = st.one_of(
        st.integers(min_value=1, max_value=30),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=10**7),
        _triangular(),
        _near_triangular(),
        st.integers(min_value=10**7 - 1000, max_value=10**7),
    )
    return s.map(lambda n: f"{n}\n")
