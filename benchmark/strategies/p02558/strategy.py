import hypothesis.strategies as st

EXAMPLES = [
    "4 7\n1 0 1\n0 0 1\n0 2 3\n1 0 1\n1 1 2\n0 0 2\n1 1 3\n",
    "1 1\n0 0 0\n",
    "1 1\n1 0 0\n",
    "2 3\n0 0 1\n0 1 0\n1 0 1\n",
    # rank[x] > rank[y]: tree {0,1} rank 1 merged with singleton 2 as x
    "3 4\n0 0 1\n0 1 2\n0 2 1\n1 0 2\n",
    "8 10\n0 0 1\n0 2 3\n0 4 5\n0 6 7\n0 1 3\n0 5 7\n0 3 7\n0 0 2\n0 4 4\n1 0 6\n",
    "5 6\n0 0 1\n0 2 0\n0 3 1\n0 4 4\n1 3 2\n1 4 0\n",
    "200000 5\n0 0 199999\n0 199999 1\n1 0 1\n0 100000 0\n1 100000 199999\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "mid", "large"]))
    if mode == "small":
        n = draw(st.integers(1, 6))
    elif mode == "mid":
        n = draw(st.integers(1, 50))
    else:
        n = draw(st.integers(1, 200000))
    q = draw(st.integers(1, 200))
    p0 = draw(st.sampled_from([0.5, 0.7, 0.9]))
    lines = []
    for _ in range(q):
        t = 0 if draw(st.integers(0, 99)) < int(p0 * 100) else 1
        if mode == "large" and n > 300 and draw(st.booleans()):
            # keep a localized pool to create merges
            base = draw(st.integers(0, n - 1 - min(n - 1, 30)))
            u = base + draw(st.integers(0, min(n - 1, 30)))
            v = base + draw(st.integers(0, min(n - 1, 30)))
        else:
            u = draw(st.integers(0, n - 1))
            v = draw(st.integers(0, n - 1))
        lines.append("%d %d %d" % (t, u, v))
    return "%d %d\n" % (n, q) + "\n".join(lines) + "\n"


def inputs():
    return _gen()
