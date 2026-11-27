from hypothesis import strategies as st


def _fmt(cs):
    return str(len(cs)) + "\n" + "".join(str(x) + "\n" for x in cs)


EXAMPLES = [
    "5\n1\n2\n1\n2\n2\n",
    "6\n4\n2\n5\n4\n2\n4\n",
    "7\n1\n3\n1\n2\n3\n3\n2\n",
    "1\n200000\n",
    _fmt([7] * 200),
    _fmt([1 if i % 2 == 0 else 2 for i in range(200)]),
    _fmt([(i % 3) + 1 for i in range(200)]),
    _fmt([200000 - i for i in range(200)]),
    _fmt([1, 1, 2, 2, 1, 1, 200000, 3, 200000, 3]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "small", "runs", "large", "mixed"]))
    if mode == "small":
        k = draw(st.integers(min_value=1, max_value=6))
        cs = draw(st.lists(st.integers(min_value=1, max_value=k), min_size=n, max_size=n))
    elif mode == "runs":
        k = draw(st.integers(min_value=1, max_value=10))
        cs = []
        while len(cs) < n:
            v = draw(st.integers(min_value=1, max_value=k))
            r = draw(st.integers(min_value=1, max_value=5))
            cs.extend([v] * r)
        cs = cs[:n]
    elif mode == "large":
        cs = draw(st.lists(st.integers(min_value=1, max_value=200000), min_size=n, max_size=n))
    else:
        pool = draw(st.lists(st.integers(min_value=1, max_value=200000), min_size=1, max_size=8))
        cs = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    return _fmt(cs)


def inputs():
    return _gen()
