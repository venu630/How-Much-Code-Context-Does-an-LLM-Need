import hypothesis.strategies as st

def _fmt(n, a):
    return f"{n}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "2\n3 1 4 1 5 9\n",
    "1\n1 2 3\n",
    "3\n8 2 2 7 4 6 5 3 8\n",
    _fmt(1, [1000000000, 1, 1000000000]),
    _fmt(5, [7] * 15),
    _fmt(10, list(range(1, 31))),
    _fmt(10, list(range(30, 0, -1))),
    _fmt(66, [1000000000 if i % 2 == 0 else 1 for i in range(198)]),
    _fmt(66, [(i * 7919) % 1000000000 + 1 for i in range(198)]),
    _fmt(4, [1, 1, 1, 1, 5, 1, 5, 1, 5, 1, 5, 1]),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 66)))
    m = 3 * n
    mode = draw(st.integers(0, 4))
    if mode == 0:
        hi = draw(st.integers(1, 5))
        a = draw(st.lists(st.integers(1, hi), min_size=m, max_size=m))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=m, max_size=m))
    elif mode == 2:
        a = draw(st.lists(st.sampled_from([1, 2, 10**9 - 1, 10**9]), min_size=m, max_size=m))
    elif mode == 3:
        a = draw(st.lists(st.integers(1, 100), min_size=m, max_size=m))
        a.sort(reverse=draw(st.booleans()))
    else:
        a = draw(st.lists(st.integers(1, 20), min_size=m, max_size=m))
    return _fmt(n, a)

def inputs():
    return _gen()
