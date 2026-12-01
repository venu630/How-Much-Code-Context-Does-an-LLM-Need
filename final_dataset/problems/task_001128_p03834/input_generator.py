from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n1 2 1\n1 3 1\n2 3 3\n",
    "3 2\n1 2 1\n2 3 1\n",
    "2 1\n1 2 1000\n",
    "4 6\n1 2 1\n1 3 1\n1 4 1\n2 3 1\n2 4 1\n3 4 1\n",
    "4 6\n1 2 5\n1 3 1\n1 4 1000\n2 3 1\n2 4 7\n3 4 2\n",
    "5 4\n1 2 3\n2 3 3\n3 4 3\n4 5 3\n",
    "5 7\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n1 5 10\n1 3 2\n2 4 5\n",
    "6 9\n1 2 4\n1 3 2\n2 3 1\n2 4 5\n3 4 8\n3 5 10\n4 5 2\n4 6 6\n5 6 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=10))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = set()
    for i in range(1, n):
        p = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[p]
        edges.add((min(a, b), max(a, b)))
    remaining = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)
                 if (a, b) not in edges]
    if remaining:
        extra = draw(st.lists(st.sampled_from(remaining), unique=True,
                              max_size=min(len(remaining), 15)))
        for e in extra:
            edges.add(e)
    edges = list(edges)
    edges = draw(st.permutations(edges))
    small = draw(st.booleans())
    hi = 5 if small else 1000
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        c = draw(st.integers(min_value=1, max_value=hi))
        if draw(st.booleans()):
            a, b = b, a
        lines.append("%d %d %d" % (a, b, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
