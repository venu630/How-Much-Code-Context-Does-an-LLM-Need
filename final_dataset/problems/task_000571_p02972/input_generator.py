import hypothesis.strategies as st


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "3\n1 0 0\n",
    "5\n0 0 0 0 0\n",
    "1\n0\n",
    "1\n1\n",
    "2\n1 1\n",
    _fmt([1] * 200),
    _fmt([i % 2 for i in range(200)]),
    _fmt([(i * 7 + 3) % 5 % 2 for i in range(150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    mode = draw(st.sampled_from(["rand", "zeros", "ones", "sparse"]))
    if mode == "zeros":
        a = [0] * n
    elif mode == "ones":
        a = [1] * n
    elif mode == "sparse":
        a = [0] * n
        idx = draw(st.lists(st.integers(0, n - 1), max_size=5))
        for i in idx:
            a[i] = 1
    else:
        a = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
