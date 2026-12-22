import hypothesis.strategies as st

def _fmt(a):
    return str(len(a)) + "\n" + "".join(f"{x}\n" for x in a)

EXAMPLES = [
    "3\n1\n4\n3\n",
    "2\n5\n5\n",
    "2\n1\n200000\n",
    "2\n200000\n1\n",
    _fmt([7, 3, 7, 2, 7]),
    _fmt([200000] + [1] * 9),
    _fmt([1] * 9 + [200000]),
    _fmt([(i * 7919) % 200000 + 1 for i in range(200)]),
    _fmt([1, 1, 1, 1]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.integers(1, 5))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 200000), min_size=n, max_size=n))
    elif mode == 2:
        a = draw(st.lists(st.sampled_from([1, 2, 199999, 200000]), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
        m = max(a)
        pos = draw(st.integers(0, n - 1))
        a[pos] = m + draw(st.integers(0, 3))
    return _fmt(a)

def inputs():
    return _gen()
