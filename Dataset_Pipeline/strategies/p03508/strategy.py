# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 1\n1 3\n",
    "2 0\n",
    "9 6\n1 4\n1 8\n2 5\n3 6\n4 8\n5 7\n",
    "3 0\n",
    "3 1\n2 3\n",
    "5 3\n1 3\n1 4\n1 5\n",
    "6 4\n1 3\n2 4\n5 6\n2 5\n",
    "10 0\n",
]


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    k = draw(st.integers(min_value=1, max_value=5))
    labels = {1: 0, 2: 1}
    for v in range(3, n + 1):
        labels[v] = draw(st.integers(min_value=0, max_value=k - 1))
    cands = []
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            if labels[a] == labels[b]:
                cands.append((a, b))
    if not cands:
        return _fmt(n, [])
    edges = draw(st.lists(st.sampled_from(cands), unique=True,
                          max_size=min(200, len(cands))))
    edges.sort()
    return _fmt(n, edges)


def inputs():
    return _graph()
