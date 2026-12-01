import itertools
from hypothesis import strategies as st


def _fmt(n, edges, s, g, V, P):
    lines = [str(n), str(len(edges))]
    for a, b, c, d in edges:
        lines.append(f"{a},{b},{c},{d}")
    lines.append(f"{s},{g},{V},{P}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "6\n8\n1,2,2,2\n1,3,4,3\n1,4,4,2\n2,5,3,2\n3,4,4,2\n3,6,1,2\n4,6,1,1\n5,6,1,2\n2,4,50,30\n",
    "1\n0\n1,1,100,30\n",
    "2\n1\n1,2,0,0\n1,2,0,0\n",
    "2\n1\n2,1,1000,1000\n1,2,5000,100\n",
    "3\n3\n1,2,5,1\n2,3,5,1\n3,1,1,5\n1,3,100,10\n",
    "4\n3\n1,2,1000,1000\n2,3,1000,1000\n3,4,1000,1000\n1,4,1000,0\n",
    "3\n2\n1,2,3,4\n2,3,5,6\n2,2,10,10\n",
    "5\n10\n1,2,1,1\n1,3,1,1\n1,4,1,1\n1,5,1,1\n2,3,0,0\n2,4,0,0\n2,5,0,0\n3,4,7,7\n3,5,7,7\n4,5,7,7\n5,1,50,50\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 20), st.integers(1, 20), st.sampled_from([2, 3, 20])))
    perm = draw(st.permutations(list(range(1, n + 1))))
    pairs = set()
    for i in range(1, n):
        p = draw(st.integers(0, i - 1))
        pairs.add((perm[p], perm[i]))
    norm = set(frozenset(x) for x in pairs)
    rest = [(a, b) for a, b in itertools.combinations(range(1, n + 1), 2)
            if frozenset((a, b)) not in norm]
    maxextra = min(len(rest), 100 - len(pairs))
    k = draw(st.integers(0, max(0, maxextra)))
    if k > 0 and rest:
        idx = draw(st.lists(st.integers(0, len(rest) - 1), min_size=0, max_size=k, unique=True))
        for j in idx:
            pairs.add(rest[j])
    pairs = list(pairs)
    pairs = draw(st.permutations(pairs)) if pairs else pairs
    cost = st.one_of(st.integers(0, 1000), st.integers(0, 10), st.sampled_from([0, 1000]))
    edges = []
    for a, b in pairs:
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b, draw(cost), draw(cost)))
    s = draw(st.integers(1, n))
    g = draw(st.integers(1, n))
    V = draw(st.integers(0, 100000))
    P = draw(st.integers(0, 100000))
    return _fmt(n, edges, s, g, V, P)


def inputs():
    return _gen()
