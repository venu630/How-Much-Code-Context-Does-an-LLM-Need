import hypothesis.strategies as st

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "4\n2 2 1 3\n",
    "7\n1 1 1 1 1 1 1\n",
    "2\n1 1000000000\n",
    "3\n5 3 4\n",
    "4\n1 1 1 1\n",
    _fmt([10**9] * 200),
    _fmt(list(range(200, 0, -1))),
    _fmt([1] * 50 + [10**9, 999999999, 5, 7]),
    "5\n1000000000 1 1000000000 1 500000000\n",
]

@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode == 0:
        n = draw(st.integers(2, 3))
    elif mode <= 6:
        n = draw(st.integers(4, 12))
    else:
        n = draw(st.integers(4, 200))
    vk = draw(st.integers(0, 2))
    if vk == 0:
        hi = draw(st.integers(1, 5))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif vk == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 10**9))
        a = [v] * n
    return _fmt(a)

def inputs():
    return _gen()
