# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, arr):
    return f"{n}\n{' '.join(map(str, arr))}\n"


def _safe(n, left, mid_sorted, tail):
    return _fmt(n, list(left) + list(mid_sorted) + list(tail))


EXAMPLES = [
    "2\n3 1 4 1 5 9\n",
    "1\n1 2 3\n",
    "1\n1000000000 1 1000000000\n",
    "2\n1 1 1 1 1 1\n",
    "2\n1000000000 999999999 1 2 1000000000 3\n",
    _fmt(5, [7] * 15),
    _safe(10, list(range(10, 0, -1)), list(range(11, 21)), [11] * 10),
    _safe(60, [(i * 7919) % 1000000000 + 1 for i in range(60)],
          list(range(500000, 500060)),
          [(i * 104729) % 500000 + 1 for i in range(60)]),
    _safe(66, [1000000000] * 66, [999999000 + i for i in range(66)],
          [999999000] * 66),
]


@st.composite
def _small(draw):
    n = draw(st.integers(1, 2))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        vals = st.integers(1, 10**9)
    elif mode == 1:
        vals = st.integers(1, 5)
    else:
        vals = st.sampled_from([1, 2, 10**9 - 1, 10**9])
    arr = draw(st.lists(vals, min_size=3 * n, max_size=3 * n))
    return _fmt(n, arr)


@st.composite
def _safe_gen(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 66)))
    narrow = draw(st.booleans())
    hi = 20 if narrow else 10**9
    left = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    mid = sorted(draw(st.lists(st.integers(1, hi), min_size=n, max_size=n)))
    m = mid[0]
    tail = draw(st.lists(st.integers(1, m), min_size=n, max_size=n))
    return _safe(n, left, mid, tail)


def inputs():
    return st.one_of(_small(), _safe_gen())
