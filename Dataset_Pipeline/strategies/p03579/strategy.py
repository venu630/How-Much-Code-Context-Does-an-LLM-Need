import hypothesis.strategies as st
import itertools


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _cycle(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)] + [(n, 1)])


EXAMPLES = [
    "6 5\n1 2\n2 3\n3 4\n4 5\n5 6\n",
    "5 5\n1 2\n2 3\n3 1\n5 4\n5 1\n",
    "2 1\n1 2\n",
    "3 3\n1 2\n2 3\n1 3\n",
    _fmt(7, [(1, i) for i in range(2, 8)]),
    _fmt(6, list(itertools.combinations(range(1, 7), 2))),
    _path(16),
    _cycle(10),
    _cycle(9),
    _fmt(8, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (1, 4), (2, 7)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=16))
    parents = [None, None]  # 1-indexed; vertex 1 is the root
    depth = [0, 0]
    edges = set()
    for v in range(2, n + 1):
        p = draw(st.integers(min_value=1, max_value=v - 1))
        parents.append(p)
        depth.append(depth[p] + 1)
        edges.add((p, v))
    mode = draw(st.sampled_from(["tree", "bip", "any", "dense"]))
    cand = []
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            if (a, b) in edges:
                continue
            if mode == "bip" and depth[a] % 2 == depth[b] % 2:
                continue
            cand.append((a, b))
    if mode != "tree" and cand:
        if mode == "dense":
            mask = draw(st.lists(st.booleans(), min_size=len(cand), max_size=len(cand)))
            for c, m in zip(cand, mask):
                if m:
                    edges.add(c)
        else:
            k = draw(st.integers(min_value=0, max_value=min(len(cand), 8)))
            idxs = draw(st.lists(st.integers(min_value=0, max_value=len(cand) - 1),
                                 min_size=k, max_size=k, unique=True))
            for i in idxs:
                edges.add(cand[i])
    perm = draw(st.permutations(list(range(1, n + 1))))
    el = []
    for a, b in edges:
        x, y = perm[a - 1], perm[b - 1]
        if draw(st.booleans()):
            x, y = y, x
        el.append((x, y))
    el = draw(st.permutations(el))
    return _fmt(n, list(el))


def inputs():
    return _graph()
