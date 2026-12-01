# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n3 8 5 1\n",
    "4\n3 8 4 1\n",
    "10\n1 8 10 5 8 12 34 100 11 3\n",
    "3\n1 1 1\n",
    "3\n1 1 2\n",
    "3\n100 100 100\n",
    "10\n100 100 100 100 100 100 100 100 100 100\n",
    "3\n1 1 100\n",
    "4\n2 3 4 10\n",
]


def _fmt(L):
    return f"{len(L)}\n{' '.join(map(str, L))}\n"


@st.composite
def _boundary(draw):
    n = draw(st.integers(3, 10))
    others = draw(st.lists(st.integers(1, 30), min_size=n - 1, max_size=n - 1))
    s = sum(others)
    delta = draw(st.sampled_from([-1, 0, 1]))
    m = s + delta
    if m > 100 or m < max(others):
        others = draw(st.lists(st.integers(1, 10), min_size=n - 1, max_size=n - 1))
        m = sum(others)
    m = max(1, min(100, m))
    pos = draw(st.integers(0, n - 1))
    L = others[:pos] + [m] + others[pos:]
    return _fmt(L)


@st.composite
def _random(draw):
    n = draw(st.integers(3, 10))
    L = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    return _fmt(L)


@st.composite
def _equal(draw):
    n = draw(st.integers(3, 10))
    v = draw(st.integers(1, 100))
    return _fmt([v] * n)


def inputs():
    return st.one_of(_boundary(), _random(), _equal())
