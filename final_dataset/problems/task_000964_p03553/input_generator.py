import hypothesis.strategies as st

LIM = 10**9

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "6\n1 2 -6 4 5 3\n",
    "6\n100 -100 -100 -100 100 -100\n",
    "5\n-1 -2 -3 -4 -5\n",
    "2\n-1000 100000\n",
    "1\n1000000000\n",
    "1\n-1000000000\n",
    "1\n0\n",
    _fmt([(-1) ** i * LIM for i in range(100)]),
    _fmt([((i * 7919) % 2001 - 1000) * 1000003 % LIM * (1 if i % 3 else -1) for i in range(100)]),
    _fmt([-1] + [LIM] * 99),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 100), st.just(100)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        el = st.integers(-10, 10)
    elif mode == 1:
        el = st.integers(-LIM, LIM)
    elif mode == 2:
        el = st.sampled_from([-LIM, LIM, 0, 1, -1, LIM - 1, -LIM + 1])
    else:
        el = st.one_of(st.integers(-1000, 1000), st.integers(-LIM, LIM), st.sampled_from([-LIM, LIM]))
    a = draw(st.lists(el, min_size=n, max_size=n))
    return _fmt(a)

def inputs():
    return _gen()
