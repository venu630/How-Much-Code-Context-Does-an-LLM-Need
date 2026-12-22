# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, x, a):
    return f"{n} {len(a)} {x}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "5 3 3\n1 2 4\n",
    "7 3 2\n4 5 6\n",
    "10 7 5\n1 2 3 4 6 8 9\n",
    "3 1 1\n2\n",
    "3 1 2\n1\n",
    _fmt(100, 50, [i for i in range(1, 100) if i != 50]),
    _fmt(100, 1, list(range(2, 100))),
    _fmt(100, 99, list(range(1, 99))),
    _fmt(100, 37, [99]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=100))
    x = draw(st.integers(min_value=1, max_value=n - 1))
    cand = [i for i in range(1, n) if i != x]
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = cand[:]
    elif mode == 1:
        left = [i for i in cand if i < x]
        right = [i for i in cand if i > x]
        side = left if (left and (not right or draw(st.booleans()))) else right
        a = draw(st.lists(st.sampled_from(side), min_size=1, unique=True))
    else:
        a = draw(st.lists(st.sampled_from(cand), min_size=1, unique=True))
    a = sorted(set(a))
    return _fmt(n, x, a)


def inputs():
    return _gen()
