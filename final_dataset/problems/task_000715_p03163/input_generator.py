import hypothesis.strategies as st


def _fmt(W, items):
    lines = ["%d %d" % (len(items), W)]
    for w, v in items:
        lines.append("%d %d" % (w, v))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 8\n3 30\n4 50\n5 60\n",
    "5 5\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n",
    "6 15\n6 5\n5 6\n6 4\n6 6\n3 5\n7 2\n",
    "1 1\n1 1\n",
    "1 100000\n100000 1000000000\n",
    _fmt(500, [((i * 37) % 500 + 1, (i * 1000003) % 1000000000 + 1) for i in range(100)]),
    _fmt(100000, [((i * 7919) % 100000 + 1, (i * 999983) % 1000000000 + 1) for i in range(12)]),
    _fmt(100, [(100, 1000000000)] * 100),
    _fmt(10, [(1, 1)] * 100),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 5))
        W = draw(st.integers(1, 20))
    elif mode == 1:
        n = draw(st.integers(1, 13))
        W = draw(st.integers(1, 100000))
    else:
        n = draw(st.integers(1, 100))
        W = draw(st.integers(1, max(1, 40000 // n)))
    wstrat = draw(st.sampled_from(["any", "small", "big"]))
    if wstrat == "any":
        ws = st.integers(1, W)
    elif wstrat == "small":
        ws = st.integers(1, max(1, min(W, 10)))
    else:
        ws = st.integers(max(1, W // 2), W)
    vs = st.one_of(st.integers(1, 100), st.integers(1, 10**9), st.just(10**9))
    items = draw(st.lists(st.tuples(ws, vs), min_size=n, max_size=n))
    return _fmt(W, items)


def inputs():
    return _gen()
