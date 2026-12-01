import hypothesis.strategies as st

EXAMPLES = [
    "4 7 3\n3 2\n4 3\n2 1\n4 4\n",
    "1 1 1\n1 1\n",
    "21 77 68\n16 73\n16 99\n19 66\n2 87\n2 16\n7 17\n10 36\n10 68\n2 38\n10 74\n13 55\n21 21\n3 7\n12 41\n13 88\n18 6\n2 12\n13 87\n1 9\n2 27\n13 15\n",
    "2 1 1\n1 1\n2 1\n",
    "2 2 2\n1 1\n2 1\n",
    "3 1000000000 1000000000\n1 1\n2 1000000000\n3 999999999\n",
    "5 10 10\n1 1\n1 2\n2 3\n3 4\n2 5\n",
    "6 3 100\n1 5\n2 5\n1 5\n2 5\n3 5\n3 5\n",
    "4 1 1\n1 1000000000\n1 1000000000\n2 1000000000\n2 1000000000\n",
    "8 20 12\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(2, 30), st.integers(2, 200)))
    scale = draw(st.sampled_from(["tiny", "small", "big"]))
    if scale == "tiny":
        wmax = draw(st.integers(1, 10))
    elif scale == "small":
        wmax = draw(st.integers(1, 1000))
    else:
        wmax = 10**9
    ncol = draw(st.integers(1, n))
    # X, Y biased to be comparable to 2*wmax so swaps happen
    lim = min(10**9, 2 * wmax + 2)
    X = draw(st.one_of(st.integers(1, lim), st.integers(1, 10**9)))
    Y = draw(st.one_of(st.integers(1, lim), st.integers(max(1, wmax // 2), lim), st.integers(1, 10**9)))
    Y = max(1, min(Y, 10**9))
    X = max(1, min(X, 10**9))
    lines = ["%d %d %d" % (n, X, Y)]
    wlow = draw(st.sampled_from([1, 1, max(1, wmax // 2)]))
    for _ in range(n):
        c = draw(st.integers(1, ncol))
        w = draw(st.integers(wlow, wmax))
        lines.append("%d %d" % (c, w))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
