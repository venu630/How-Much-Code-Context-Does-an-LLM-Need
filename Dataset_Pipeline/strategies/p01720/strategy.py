# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2 1 3\n1 2\n2 3\n",
    "9 8 7 8\n2 6\n4 9\n8 6\n9 2\n3 8\n1 8\n8 5\n7 9\n",
    "4 3 1 4\n1 2\n3 4\n4 1\n",
    "9 7 8 9\n9 6\n6 5\n3 6\n3 7\n2 5\n8 5\n1 4\n",
    "2 1 1 2\n1 2\n",
    "2 2 2 1\n1 2\n2 1\n",
    "6 5 1 6\n1 2\n2 3\n3 4\n4 5\n5 6\n",
    "5 10 1 5\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n",
    "10 4 3 7\n3 1\n1 7\n2 9\n9 10\n",
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    s = draw(st.integers(min_value=1, max_value=n))
    t = draw(st.integers(min_value=1, max_value=n).filter(lambda x: x != s))
    others = [v for v in range(1, n + 1) if v != s and v != t]
    perm = draw(st.permutations(others))
    k = draw(st.integers(min_value=0, max_value=len(others)))
    path = [s] + list(perm[:k]) + [t]
    edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    extra = draw(st.integers(min_value=0, max_value=min(200, n * 4)))
    for _ in range(extra):
        x = draw(st.integers(min_value=1, max_value=n))
        y = draw(st.integers(min_value=1, max_value=n).filter(lambda z: z != x))
        edges.append((x, y))
    edges = draw(st.permutations(edges))
    out = []
    for (x, y) in edges:
        if draw(st.booleans()):
            x, y = y, x
        out.append("%d %d" % (x, y))
    return "%d %d %d %d\n" % (n, len(edges), s, t) + "\n".join(out) + "\n"


def inputs():
    return _graph()
