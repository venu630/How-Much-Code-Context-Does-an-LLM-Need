# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10 ** 18

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "2\n1000000000 1000000000\n",
    "3\n101 9901 999999000001\n",
    "31\n4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5 0\n",
    "2\n0 0\n",
    "2\n1000000000000000000 1\n",
    "2\n1000000000000000000 1000000000000000000\n",
    "3\n1000000000000000000 1000000000000000000 0\n",
    _fmt([1] * 199 + [LIM]),
    _fmt([2] * 60),
    "2\n1000000000000000000 2\n",
]

_val = st.one_of(
    st.just(0),
    st.just(1),
    st.integers(min_value=0, max_value=10),
    st.integers(min_value=0, max_value=10 ** 6),
    st.integers(min_value=0, max_value=LIM),
    st.sampled_from([LIM, LIM - 1, 10 ** 9, 10 ** 9 + 1, 10 ** 6, 2]),
)

@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(2, 5))
        a = draw(st.lists(_val, min_size=n, max_size=n))
    elif mode == 1:
        n = draw(st.integers(2, 200))
        a = draw(st.lists(_val, min_size=n, max_size=n))
    elif mode == 2:
        # mostly ones with a few factors near boundary
        n = draw(st.integers(2, 200))
        a = [1] * n
        k = draw(st.integers(1, min(n, 4)))
        for _ in range(k):
            idx = draw(st.integers(0, n - 1))
            a[idx] = draw(st.sampled_from([10 ** 9, 10 ** 9 + 1, 10 ** 6, 10 ** 3, LIM, 2, 5, 10]))
    else:
        # overflow then possibly a zero at end
        n = draw(st.integers(2, 200))
        a = draw(st.lists(st.integers(1, LIM), min_size=n - 1, max_size=n - 1))
        a.append(draw(st.sampled_from([0, 1, 2])))
    return _fmt(a)

def inputs():
    return _gen()
