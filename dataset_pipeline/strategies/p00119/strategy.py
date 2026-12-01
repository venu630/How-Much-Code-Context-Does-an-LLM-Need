# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(m, edges):
    lines = [str(m), str(len(edges))] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


def _chain(m):
    return _fmt(m, [(i, i + 1) for i in range(1, m)])


def _star(m, tama):
    others = [i for i in range(1, m + 1) if i != tama]
    return _fmt(m, [(x, tama) for x in others])


def _dense(m):
    # order 1..m, Tama = m; all forward pairs up to 100
    edges = []
    for i in range(1, m + 1):
        for j in range(i + 1, m + 1):
            if len(edges) < 100:
                edges.append((i, j))
    # ensure each node has an outgoing edge (to m)
    have = {a for a, _ in edges}
    for i in range(1, m):
        if i not in have:
            edges[-1] = (i, m)
            have = {a for a, _ in edges}
    return _fmt(m, edges)


EXAMPLES = [
    "6\n7\n5 2\n1 4\n3 5\n4 2\n1 6\n6 4\n3 4\n",
    "2\n1\n1 2\n",
    "2\n1\n2 1\n",
    _chain(20),
    _star(20, 7),
    _star(3, 1),
    "20\n" + "\n".join([str(19)] + ["%d %d" % (i + 1, i) for i in range(1, 20)]) + "\n",
    "5\n6\n3 1\n3 4\n4 1\n2 5\n5 1\n2 3\n",
]


@st.composite
def _gen(draw):
    m = draw(st.integers(min_value=2, max_value=20))
    order = draw(st.permutations(list(range(1, m + 1))))
    edges = []
    for i in range(m - 1):
        j = draw(st.integers(min_value=i + 1, max_value=m - 1))
        edges.append((order[i], order[j]))
    max_extra = 100 - len(edges)
    extra = draw(st.integers(min_value=0, max_value=min(max_extra, 60)))
    for _ in range(extra):
        i = draw(st.integers(min_value=0, max_value=m - 2))
        j = draw(st.integers(min_value=i + 1, max_value=m - 1))
        edges.append((order[i], order[j]))
    dedup = draw(st.booleans())
    if dedup:
        seen = set()
        ne = []
        for e in edges:
            if e not in seen:
                seen.add(e)
                ne.append(e)
        edges = ne
    edges = draw(st.permutations(edges))
    return _fmt(m, list(edges))


def inputs():
    return _gen()
