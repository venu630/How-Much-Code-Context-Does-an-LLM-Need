import hypothesis.strategies as st


def _fmt(n, x, a):
    return f"{n} {x}\n" + " ".join(map(str, a)) + "\n"


EXAMPLES = [
    "2 10\n1 100\n",
    "3 10\n100 1 100\n",
    "4 10\n1 2 3 4\n",
    "2 1\n1 1\n",
    "2 1000000000\n1000000000 1000000000\n",
    _fmt(200, 1, [10**9 if i % 7 else 1 for i in range(200)]),
    _fmt(200, 10**9, [10**9 - i for i in range(200)]),
    _fmt(150, 5, [(i * 37) % 101 + 1 for i in range(150)]),
    _fmt(5, 3, [7, 7, 7, 7, 7]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 60), st.integers(150, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        val = st.integers(1, 10)
        xs = st.integers(1, 10)
    elif mode == 1:
        val = st.integers(1, 10**9)
        xs = st.integers(1, 10**9)
    elif mode == 2:
        val = st.integers(1, 1000)
        xs = st.integers(1, 100)
    else:
        val = st.sampled_from([1, 2, 10**9, 10**9 - 1, 500000000])
        xs = st.sampled_from([1, 10**9, 2, 1000])
    x = draw(xs)
    a = draw(st.lists(val, min_size=n, max_size=n))
    return _fmt(n, x, a)


def inputs():
    return _gen()
