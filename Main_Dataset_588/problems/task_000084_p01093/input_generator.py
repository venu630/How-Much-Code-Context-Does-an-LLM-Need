import hypothesis.strategies as st

EXAMPLES = [
    "5\n10 10 10 10 10\n5\n1 5 8 9 11\n7\n11 34 83 47 59 29 70\n0\n",
    "2\n0 1000000\n0\n",
    "2\n0 0\n0\n",
    "3\n1000000 0 500000\n2\n7 7\n0\n",
    "200\n" + " ".join(str(i * 5000) for i in range(200)) + "\n0\n",
    "4\n9 3 1 7\n3\n100 50 75\n6\n999999 1000000 0 1 2 3\n0\n",
    "150\n" + " ".join(str((i * 7919) % 1000001) for i in range(150)) + "\n0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    mode = draw(st.sampled_from(["any", "small", "dup", "spread"]))
    if mode == "any":
        vals = draw(st.lists(st.integers(0, 1000000), min_size=n, max_size=n))
    elif mode == "small":
        vals = draw(st.lists(st.integers(0, 20), min_size=n, max_size=n))
    elif mode == "dup":
        base = draw(st.lists(st.integers(0, 1000000), min_size=1, max_size=max(1, n // 2)))
        vals = draw(st.lists(st.sampled_from(base), min_size=n, max_size=n))
    else:
        step = 1000000 // (n - 1)
        start = draw(st.integers(0, 1000000 - step * (n - 1)))
        vals = [start + i * step for i in range(n)]
        vals = draw(st.permutations(vals))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    @st.composite
    def _all(draw):
        ds = draw(st.lists(_dataset(), min_size=1, max_size=5))
        return "".join(ds) + "0\n"
    return _all()
