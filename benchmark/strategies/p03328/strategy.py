# MASK_UNREACHABLE
from hypothesis import strategies as st


def _h(k):
    return k * (k + 1) // 2


def _make(k, x):
    return f"{_h(k) - x} {_h(k + 1) - x}\n"


EXAMPLES = [
    "8 13\n",
    "54 65\n",
    _make(2, 1),          # smallest tower pair, depth 1
    _make(2, 2),          # a = 1
    _make(998, 1),        # largest pair, minimal depth
    _make(998, _h(998) - 1),  # largest pair, a = 1
    _make(500, 1000),
    _make(3, 5),
]


@st.composite
def _gen(draw):
    k = draw(st.one_of(
        st.integers(min_value=2, max_value=998),
        st.sampled_from([2, 3, 4, 997, 998]),
    ))
    hk = _h(k)
    x = draw(st.one_of(
        st.integers(min_value=1, max_value=hk - 1),
        st.sampled_from([1, hk - 1]),
    ))
    return _make(k, x)


def inputs():
    return _gen()
