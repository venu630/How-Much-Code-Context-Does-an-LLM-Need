# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 4\n1 2\n2 3\n3 4\n4 2\n",
    "6 9\n3 4\n6 1\n2 4\n5 3\n4 6\n1 5\n6 2\n4 5\n5 6\n",
    "2 1\n1 2\n",
    "2 1\n2 1\n",
    "3 3\n1 2\n2 3\n3 1\n",
    _fmt(150, [(i, i + 1) for i in range(1, 150)]),
    _fmt(150, [(1, i) for i in range(2, 151)]),
    _fmt(20, [(a, b) for a in range(1, 21) for b in range(a + 1, 21)]),
    _fmt(100, [(i + 1, i) for i in range(100, 1, -1)] + [(1, 100), (50, 1)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    seen = set()
    for i in range(1, n):
        p = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[p]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
        seen.add((min(a, b), max(a, b)))
    extra = draw(st.lists(
        st.tuples(st.integers(min_value=1, max_value=n),
                  st.integers(min_value=1, max_value=n)),
        max_size=80))
    for a, b in extra:
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key in seen:
            continue
        seen.add(key)
        edges.append((a, b))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    return _fmt(n, edges)


def inputs():
    return _graph()
