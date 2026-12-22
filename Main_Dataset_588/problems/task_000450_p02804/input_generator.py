import hypothesis.strategies as st

EXAMPLES = [
    "4 2\n1 1 3 4\n",
    "6 3\n10 10 10 -10 -10 -10\n",
    "3 1\n1 1 1\n",
    "10 6\n1000000000 1000000000 1000000000 1000000000 1000000000 0 0 0 0 0\n",
    "1 1\n-1000000000\n",
    "2 2\n-1000000000 1000000000\n",
    "5 5\n3 -2 7 0 7\n",
    "200 100\n" + " ".join(str((i * 7919) % 2000000001 - 1000000000) for i in range(200)) + "\n",
    "200 2\n" + " ".join(str(1000000000 if i % 2 else -1000000000) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    if n >= 2:
        k = draw(st.one_of(
            st.integers(2, n),
            st.just(n),
            st.just(2),
            st.integers(1, n),
        ))
    else:
        k = 1
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = st.integers(-10**9, 10**9)
    elif mode == 1:
        vals = st.integers(-5, 5)
    elif mode == 2:
        vals = st.sampled_from([-10**9, 0, 10**9])
    else:
        vals = st.integers(-1000, 1000)
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
