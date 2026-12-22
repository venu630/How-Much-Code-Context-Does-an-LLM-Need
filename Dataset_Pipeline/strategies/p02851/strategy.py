import hypothesis.strategies as st

EXAMPLES = [
    "5 4\n1 4 2 3 5\n",
    "8 4\n4 2 4 2 4 2 4 2\n",
    "10 7\n14 15 92 65 35 89 79 32 38 46\n",
    "1 1\n1\n",
    "1 2\n1\n",
    "3 1\n1000000000 1000000000 1000000000\n",
    "6 6\n1 1 1 1 1 1\n",
    "6 2\n3 3 3 3 3 3\n",
    "4 5000\n1 2 3 4\n",
    "200 3\n" + " ".join(str((i % 5) + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 9))
    if mode < 7:
        k = draw(st.integers(1, n))
    else:
        k = draw(st.integers(n + 1, n + 5000))
    amode = draw(st.integers(0, 2))
    if amode == 0:
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif amode == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        # values near multiples of k plus small offsets to create collisions
        base = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
        offs = draw(st.lists(st.integers(0, 2), min_size=n, max_size=n))
        a = []
        for b, o in zip(base, offs):
            v = b * k + o
            if v < 1:
                v = 1
            if v > 10**9:
                v = 10**9
            a.append(v)
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
