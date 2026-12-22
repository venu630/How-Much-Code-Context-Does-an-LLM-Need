import hypothesis.strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join("%d %d\n" % (a, b) for a, b in edges) if edges else str(n) + "\n"


def _star_center2(n):
    return _fmt(n, [(2, i) for i in range(1, n + 1) if i != 2])


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _binary(n):
    return _fmt(n, [(i // 2, i) for i in range(2, n + 1)])


def _spider_leaf_root(legs, leglen):
    # vertex 1 is a leaf attached to center 2; center has many legs
    edges = [(1, 2)]
    cur = 3
    for _ in range(legs):
        prev = 2
        for _ in range(leglen):
            edges.append((prev, cur))
            prev = cur
            cur += 1
    return _fmt(cur - 1, edges)


EXAMPLES = [
    "7\n1 2\n2 3\n2 4\n4 5\n4 6\n6 7\n",
    "8\n1 2\n2 3\n3 4\n4 5\n5 6\n5 7\n5 8\n",
    "10\n1 2\n2 3\n3 4\n2 5\n6 5\n6 7\n7 8\n5 9\n10 5\n",
    "2\n1 2\n",
    _star_center2(200),
    _path(200),
    _binary(127),
    _spider_leaf_root(7, 5),
    _spider_leaf_root(6, 3),
    _fmt(5, [(1, 2), (1, 3), (1, 4), (1, 5)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 12), st.integers(2, 60), st.integers(100, 200)))
    kind = draw(st.sampled_from(["random", "bushy", "bushy", "caterpillar", "path", "spider"]))
    parent = [None, None]  # 1-indexed, parent of node i for i>=2 (labels before permutation)
    if kind == "random":
        for i in range(2, n + 1):
            parent.append(draw(st.integers(1, i - 1)))
    elif kind == "bushy":
        w = draw(st.integers(1, 6))
        for i in range(2, n + 1):
            lo = max(1, i - w)
            parent.append(draw(st.integers(lo, i - 1)) if draw(st.booleans()) else draw(st.integers(max(1, (i - 1) // 3), i - 1)))
    elif kind == "caterpillar":
        spine = draw(st.integers(1, n - 1))
        for i in range(2, n + 1):
            if i <= spine + 1:
                parent.append(i - 1)
            else:
                parent.append(draw(st.integers(1, spine + 1)))
    elif kind == "path":
        for i in range(2, n + 1):
            parent.append(i - 1)
    else:  # spider
        legs = draw(st.integers(1, max(1, n - 1)))
        center = 1
        for i in range(2, n + 1):
            if i - 1 <= legs:
                parent.append(center)
            else:
                parent.append(i - legs)
    edges = [(parent[i], i) for i in range(2, n + 1)]
    relabel = draw(st.booleans())
    if relabel:
        perm = draw(st.permutations(list(range(1, n + 1))))
        mp = {i + 1: perm[i] for i in range(n)}
        edges = [(mp[a], mp[b]) for a, b in edges]
    else:
        # make vertex 1 a leaf sometimes by swapping labels 1 and n
        if draw(st.booleans()) and n > 2:
            def sw(x):
                return n if x == 1 else (1 if x == n else x)
            edges = [(sw(a), sw(b)) for a, b in edges]
    if draw(st.booleans()):
        order = draw(st.permutations(list(range(len(edges)))))
        edges = [edges[j] for j in order]
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    edges = [(b, a) if f else (a, b) for (a, b), f in zip(edges, flips)]
    return _fmt(n, edges)


def inputs():
    return _tree()
