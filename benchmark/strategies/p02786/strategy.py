# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXH = 10**12

EXAMPLES = [
    "2\n",
    "4\n",
    "1000000000000\n",
    "1\n",
    "3\n",
    "549755813888\n",
    "549755813887\n",
    "999999999999\n",
]


@st.composite
def _pow_near(draw):
    k = draw(st.integers(min_value=0, max_value=39))
    d = draw(st.integers(min_value=-1, max_value=1))
    v = (1 << k) + d
    v = max(1, min(MAXH, v))
    return v


def inputs():
    s = st.one_of(
        st.integers(min_value=1, max_value=20),
        _pow_near(),
        st.just(MAXH),
        st.integers(min_value=1, max_value=MAXH),
    )
    return s.map(lambda h: f"{h}\n")
