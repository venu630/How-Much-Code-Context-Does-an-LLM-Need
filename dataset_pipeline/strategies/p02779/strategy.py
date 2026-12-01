# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "5\n2 6 1 4 5\n",
    "6\n4 1 3 1 6 2\n",
    "2\n10000000 10000000\n",
    "2\n1 1000000000\n",
    "2\n1000000000 1000000000\n",
    _fmt(list(range(1, 201))),
    _fmt([7] * 200),
    _fmt(list(range(1000000000, 999999800, -1)) + [1000000000][:0]),
    _fmt([i * 3 + 1 for i in range(199)] + [1]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.sampled_from([10, 1000, 10**9]))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n, unique=True))
    elif mode == 2:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n, unique=True))
        i = draw(st.integers(0, n - 1))
        j = draw(st.integers(0, n - 1).filter(lambda x: x != i))
        a[j] = a[i]
    else:
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    return _fmt(a)

def inputs():
    return _gen()
