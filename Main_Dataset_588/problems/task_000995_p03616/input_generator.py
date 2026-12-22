import hypothesis.strategies as st


def _fmt(X, r, qs):
    lines = [str(X), str(len(r)), " ".join(map(str, r)), str(len(qs))]
    for t, a in qs:
        lines.append("%d %d" % (t, a))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "180\n3\n60 120 180\n3\n30 90\n61 1\n180 180\n",
    "100\n1\n100000\n4\n0 100\n90 100\n100 100\n101 100\n",
    "100\n5\n48 141 231 314 425\n7\n0 19\n50 98\n143 30\n231 55\n342 0\n365 100\n600 10\n",
    "1\n1\n1\n1\n0 0\n",
    "1\n2\n1 2\n3\n0 1\n1 0\n1000000000 1\n",
    "1000000000\n3\n1 999999999 1000000000\n4\n0 1000000000\n1 0\n999999999 500000000\n1000000000 1000000000\n",
    "10\n6\n1 2 3 4 5 6\n7\n0 5\n1 10\n2 0\n3 7\n4 3\n6 10\n7 0\n",
    "5\n4\n3 20 21 40\n5\n2 5\n10 0\n20 3\n25 5\n50 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["tiny", "small", "mid", "big"]))
    if mode == "tiny":
        X = draw(st.integers(1, 5))
        maxR = draw(st.integers(1, 20))
        maxT = draw(st.integers(0, 25))
    elif mode == "small":
        X = draw(st.integers(1, 100))
        maxR = draw(st.integers(1, 500))
        maxT = draw(st.integers(0, 600))
    elif mode == "mid":
        X = draw(st.integers(1, 10000))
        maxR = draw(st.integers(1, 100000))
        maxT = draw(st.integers(0, 100000))
    else:
        X = draw(st.integers(1, 10**9))
        maxR = 10**9
        maxT = 10**9
    k = draw(st.integers(1, min(60, maxR)))
    r = sorted(draw(st.lists(st.integers(1, maxR), min_size=k, max_size=k, unique=True)))
    q = draw(st.integers(1, min(60, maxT + 1)))
    ts = sorted(draw(st.lists(st.integers(0, maxT), min_size=q, max_size=q, unique=True)))
    a_strat = st.one_of(st.integers(0, X), st.sampled_from([0, X]))
    qs = [(t, draw(a_strat)) for t in ts]
    return _fmt(X, r, qs)


def inputs():
    return _gen()
