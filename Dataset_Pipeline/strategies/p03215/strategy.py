# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, k, a):
    return f"{n} {k}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "4 2\n2 5 2 5\n",
    "8 4\n9 1 8 2 7 5 6 4\n",
    "2 1\n1 1\n",
    "2 3\n1 1\n",
    "2 3\n1000000000 1000000000\n",
    _fmt(200, 20100, [1000000000] * 200),
    _fmt(200, 1, [10**9 - i for i in range(200)]),
    _fmt(150, 5000, [(i * 7919) % 1000 + 1 for i in range(150)]),
    "3 6\n1 2 4\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 10**9))
        a = [v] * n
    m = n * (n + 1) // 2
    kmode = draw(st.integers(0, 3))
    if kmode == 0:
        k = draw(st.integers(1, min(m, 5)))
    elif kmode == 1:
        k = draw(st.integers(max(1, m - 5), m))
    else:
        k = draw(st.integers(1, m))
    return _fmt(n, k, a)


def inputs():
    return _gen()
