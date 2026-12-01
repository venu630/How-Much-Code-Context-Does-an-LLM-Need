# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 2 3 1\n",
    "2 3 2 0\n",
    "1000000000 1000000000 1000000000 1000000000000000000\n",
    "1 1 1 0\n",
    "1 1000000000 1 999999999999999999\n",
    "1000000000 1 1000000000 1000000000000000000\n",
    "5 7 9 2\n",
    "1000000000 1 1 1\n",
]


@st.composite
def _gen(draw):
    val = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.sampled_from([1, 10**9, 10**9 - 1, 2]),
    )
    a = draw(val)
    b = draw(st.one_of(val, st.just(a)))
    c = draw(val)
    k = draw(st.one_of(
        st.integers(min_value=0, max_value=10),
        st.integers(min_value=0, max_value=10**18),
        st.sampled_from([0, 1, 10**18, 10**18 - 1]),
    ))
    return f"{a} {b} {c} {k}\n"


def inputs():
    return _gen()
