import hypothesis.strategies as st

MAX_M = 12


def _fmt(n, edges, pairs):
    lines = [str(n)]
    lines += ["%d %d" % e for e in edges]
    lines.append(str(len(pairs)))
    lines += ["%d %d" % p for p in pairs]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1 2\n2 3\n1\n1 3\n",
    "2\n1 2\n1\n1 2\n",
    "5\n1 2\n3 2\n3 4\n5 3\n3\n1 3\n2 4\n2 5\n",
    "8\n1 2\n2 3\n4 3\n2 5\n6 3\n6 7\n8 6\n5\n2 7\n3 5\n1 6\n2 8\n7 8\n",
    # path of 50
    _fmt(50, [(i, i + 1) for i in range(1, 50)],
         [(1, 50), (2, 49), (10, 20), (25, 26), (1, 2), (30, 45), (5, 40), (17, 33), (3, 4), (48, 50)]),
    # star of 50 centered at 50
    _fmt(50, [(50, i) for i in range(1, 50)],
         [(1, 2), (3, 50), (4, 5), (1, 49), (10, 11), (20, 30), (7, 50), (8, 9), (12, 13), (14, 15), (16, 17), (18, 19)]),
    # small tree, all pairs (n=4 -> 6 pairs)
    _fmt(4, [(2, 1), (3, 1), (4, 3)],
         [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),
    # deep tree rooted away from 1
    _fmt(10, [(10, 9), (9, 8), (8, 7), (7, 1), (1, 6), (6, 5), (5, 4), (4, 3), (3, 2)],
         [(2, 10), (1, 9), (3, 6), (4, 8), (5, 7), (1, 2), (2, 3)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    perm = draw(st.permutations(list(range(1, n + 1))))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))
    edges = []
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            p = draw(st.integers(min_value=max(0, i - 2), max_value=i - 1))
        else:
            p = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[p], perm[i]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges))
    allpairs = [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1)]
    maxm = min(MAX_M, len(allpairs))
    pairs = draw(st.lists(st.sampled_from(allpairs), min_size=1, max_size=maxm, unique=True))
    return _fmt(n, list(edges), pairs)


def inputs():
    return _gen()
