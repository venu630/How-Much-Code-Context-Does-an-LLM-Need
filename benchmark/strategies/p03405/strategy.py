# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n2\n1 2 1\n2 3 1\n3 1 1\n",
    "3 3\n3\n1 2 1\n2 3 1\n3 1 2\n",
    "5 4\n1\n1 2 3\n1 3 3\n2 4 6\n2 5 8\n",
    "8 10\n49\n4 6 10\n8 4 11\n5 8 9\n1 8 10\n3 8 128773450\n7 8 10\n4 2 4\n3 4 1\n3 1 13\n5 2 2\n",
    "2 1\n5\n1 2 5\n",
    "4 6\n3\n1 2 1\n1 3 1\n1 4 1\n2 3 1\n2 4 1\n3 4 1\n",
    "4 3\n3000000000\n1 2 1000000000\n2 3 1000000000\n3 4 1000000000\n",
    "4 4\n1000000000000\n1 2 1\n2 3 2\n3 4 3\n4 1 4\n",
]


def _forced_mst(n, edges, k):
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    w0, u0, v0 = edges[k]
    total = w0
    parent[find(u0)] = find(v0)
    for w, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
    return total


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 14))
    parents = [draw(st.integers(0, i - 1)) for i in range(1, n)]
    tree = set()
    for i, p in enumerate(parents, start=1):
        tree.add((p, i))
    others = [(a, b) for a in range(n) for b in range(a + 1, n) if (a, b) not in tree]
    extra_cnt = draw(st.integers(0, min(len(others), 60 - len(tree))))
    extra = []
    if extra_cnt > 0:
        idxs = draw(st.lists(st.integers(0, len(others) - 1), min_size=extra_cnt,
                             max_size=extra_cnt, unique=True))
        extra = [others[i] for i in idxs]
    pairs = list(tree) + extra
    pairs = draw(st.permutations(pairs))
    small = draw(st.booleans())
    edges = []
    for (a, b) in pairs:
        if small:
            w = draw(st.integers(1, 5))
        else:
            w = draw(st.integers(1, 10 ** 9))
        if draw(st.booleans()):
            a, b = b, a
        edges.append((w, a, b))
    vals = [_forced_mst(n, edges, k) for k in range(len(edges))]
    mode = draw(st.integers(0, 4))
    if mode <= 2:
        x = draw(st.sampled_from(vals))
    elif mode == 3:
        x = draw(st.sampled_from(vals)) + draw(st.integers(-1, 1))
        x = max(1, min(x, 10 ** 12))
    else:
        x = draw(st.integers(1, 10 ** 12))
    lines = ["%d %d" % (n, len(edges)), str(x)]
    for w, a, b in edges:
        lines.append("%d %d %d" % (a + 1, b + 1, w))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
