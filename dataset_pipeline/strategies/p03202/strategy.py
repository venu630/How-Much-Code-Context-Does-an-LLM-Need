from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 2 1\n",
    "5\n2 3 2 1 2\n",
    "1\n1000000000\n",
    "1\n1\n",
    "2\n1 1\n",
    "4\n1 1 1 1\n",
    "6\n1 2 3 4 5 6\n",
    "8\n5 5 5 5 5 5 5 5\n",
    "10\n3 1 3 1 2 2 3 1 1 2\n",
    "200\n" + " ".join(str((i % 7) + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["tiny", "small", "inc", "dec", "wave", "mid", "ones"]))
    if n == 1:
        v = draw(st.one_of(st.integers(1, 10), st.just(10**9), st.integers(1, 10**9)))
        return "1\n%d\n" % v
    if mode == "tiny":
        a = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    elif mode == "small":
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == "inc":
        base = draw(st.integers(1, 50))
        steps = draw(st.lists(st.integers(0, 2), min_size=n, max_size=n))
        a = []
        cur = base
        for s in steps:
            cur = min(300, cur + s)
            a.append(cur)
    elif mode == "dec":
        start = draw(st.integers(1, 300))
        steps = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
        a = []
        cur = start
        for s in steps:
            cur = max(1, cur - s)
            a.append(cur)
    elif mode == "wave":
        period = draw(st.integers(2, 10))
        hi = draw(st.integers(2, 20))
        a = [((i % period) * hi) // period + 1 for i in range(n)]
    elif mode == "mid":
        a = draw(st.lists(st.integers(1, 300), min_size=n, max_size=n))
    else:
        a = [1] * n
    return "%d\n%s\n" % (n, " ".join(map(str, a)))


def inputs():
    return _gen()
