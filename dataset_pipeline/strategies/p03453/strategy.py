import hypothesis.strategies as st

EXAMPLES = [
    "4 4\n1 3\n1 2 1\n2 3 1\n3 4 1\n4 1 1\n",
    "3 3\n1 3\n1 2 1\n2 3 1\n3 1 2\n",
    "8 13\n4 2\n7 3 9\n6 2 3\n1 6 4\n7 6 9\n3 8 9\n1 2 2\n2 8 12\n8 6 9\n2 5 5\n4 2 18\n5 3 7\n5 1 515371567\n4 8 6\n",
    "2 1\n1 2\n1 2 1\n",
    "2 1\n2 1\n2 1 1000000000\n",
    "9 12\n1 9\n1 2 1\n2 3 1\n4 5 1\n5 6 1\n7 8 1\n8 9 1\n1 4 1\n2 5 1\n3 6 1\n4 7 1\n5 8 1\n6 9 1\n",
    "4 6\n1 2\n1 2 1\n1 3 1\n1 4 1\n2 3 1\n2 4 1\n3 4 1\n",
    "3 2\n1 3\n1 2 1000000000\n2 3 1000000000\n",
    "4 4\n1 4\n1 2 1\n2 4 2\n1 3 2\n3 4 1\n",
    "5 6\n1 5\n1 2 1\n1 3 1\n1 4 1\n2 5 1\n3 5 1\n4 5 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=30))
    edges = []
    present = set()
    for i in range(2, n + 1):
        p = draw(st.integers(min_value=1, max_value=i - 1))
        edges.append((p, i))
        present.add((p, i))
    others = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1) if (a, b) not in present]
    if others:
        idxs = draw(st.lists(st.integers(min_value=0, max_value=len(others) - 1),
                             unique=True, max_size=min(len(others), 120)))
        for k in idxs:
            edges.append(others[k])
    mode = draw(st.sampled_from(["small", "small", "ones", "mid", "large"]))
    if mode == "ones":
        wst = st.just(1)
    elif mode == "small":
        wst = st.integers(min_value=1, max_value=3)
    elif mode == "mid":
        wst = st.integers(min_value=1, max_value=20)
    else:
        wst = st.one_of(st.integers(min_value=1, max_value=10**9),
                        st.integers(min_value=10**9 - 3, max_value=10**9))
    edges = draw(st.permutations(edges))
    lines = []
    for (a, b) in edges:
        if draw(st.booleans()):
            a, b = b, a
        w = draw(wst)
        lines.append("%d %d %d" % (a, b, w))
    s = draw(st.integers(min_value=1, max_value=n))
    t = draw(st.integers(min_value=1, max_value=n).filter(lambda x: x != s))
    return "%d %d\n%d %d\n" % (n, len(edges), s, t) + "\n".join(lines) + "\n"


def inputs():
    return _gen()
