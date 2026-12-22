import hypothesis.strategies as st


def _fmt(n, segs):
    lines = [f"{n} {len(segs)}"] + [f"{l} {r}" for l, r in segs]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5 2\n1 1\n3 4\n",
    "5 2\n3 3\n5 5\n",
    "5 1\n1 2\n",
    "60 3\n5 8\n1 3\n10 15\n",
    "2 1\n1 1\n",
    "2 2\n2 2\n1 1\n",
    "2 1\n2 2\n",
    "10 10\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n9 9\n10 10\n",
    "20000 10\n1 1\n3 5\n7 20\n25 25\n30 100\n101 200\n300 1000\n1001 1001\n2000 5000\n6000 20000\n",
    "200 1\n1 200\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 12), st.integers(2, 60), st.integers(2, 3000)))
    k = draw(st.integers(1, min(n, 10)))
    b = draw(st.lists(st.integers(1, n + k), min_size=2 * k, max_size=2 * k, unique=True))
    b.sort()
    segs = []
    for i in range(k):
        l = b[2 * i] - i
        r = b[2 * i + 1] - (i + 1)
        segs.append((l, r))
    segs = draw(st.permutations(segs))
    return _fmt(n, list(segs))


def inputs():
    return _gen()
