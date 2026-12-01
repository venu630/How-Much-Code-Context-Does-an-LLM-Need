import hypothesis.strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "7 9\n1 2\n1 3\n2 3\n1 4\n1 5\n4 5\n1 6\n1 7\n6 7\n",
    "3 3\n1 2\n2 3\n3 1\n",
    "18 27\n17 7\n12 15\n18 17\n13 18\n13 6\n5 7\n7 1\n14 5\n15 11\n7 6\n1 9\n5 4\n18 16\n4 6\n7 2\n7 11\n6 3\n12 14\n5 2\n10 5\n7 8\n10 15\n3 15\n9 8\n7 15\n5 16\n18 15\n",
    "2 1\n1 2\n",
    "5 5\n1 2\n2 3\n3 1\n1 4\n4 5\n",
    "5 6\n1 2\n2 3\n3 1\n1 4\n4 5\n5 1\n",
    "5 10\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n",
    "6 8\n1 3\n3 2\n1 4\n4 2\n1 5\n5 2\n1 6\n6 2\n",
    "4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    "6 9\n1 2\n2 3\n3 1\n3 4\n4 5\n5 3\n1 6\n6 5\n5 1\n",
]


@st.composite
def _tree_plus(draw):
    n = draw(st.integers(2, 40))
    edges = set()
    for v in range(1, n):
        p = draw(st.integers(0, v - 1))
        edges.add((p, v))
    maxe = n * (n - 1) // 2
    extra = draw(st.integers(0, min(60, maxe - len(edges))))
    for _ in range(extra):
        a = draw(st.integers(0, n - 1))
        b = draw(st.integers(0, n - 1))
        if a == b:
            continue
        e = (min(a, b), max(a, b))
        edges.add(e)
    return n, list(edges)


@st.composite
def _cycles(draw):
    edges = set()
    L = draw(st.integers(3, 8))
    n = L
    for i in range(L):
        a, b = i, (i + 1) % L
        edges.add((min(a, b), max(a, b)))
    k_cycles = draw(st.integers(0, 6))
    for _ in range(k_cycles):
        if n > 80 or len(edges) > 150:
            break
        k = draw(st.integers(1, min(4, n)))
        ex = draw(st.lists(st.integers(0, n - 1), min_size=k, max_size=k, unique=True))
        seq = []
        for idx in range(k):
            seq.append(ex[idx])
            if k == 1:
                cnt = draw(st.integers(2, 4))
            elif k == 2:
                cnt = draw(st.integers(1, 3))
            else:
                cnt = draw(st.integers(0, 2))
                a, b = ex[idx], ex[(idx + 1) % k]
                if cnt == 0 and (min(a, b), max(a, b)) in edges:
                    cnt = 1
            for _ in range(cnt):
                seq.append(n)
                n += 1
        new_edges = []
        for i in range(len(seq)):
            a, b = seq[i], seq[(i + 1) % len(seq)]
            new_edges.append((min(a, b), max(a, b)))
        if len(set(new_edges)) != len(new_edges) or any(e in edges for e in new_edges):
            continue
        edges.update(new_edges)
    # optional odd perturbation
    if draw(st.integers(0, 3)) == 0:
        a = draw(st.integers(0, n - 1))
        b = draw(st.integers(0, n - 1))
        if a != b:
            edges.add((min(a, b), max(a, b)))
    # ensure all vertices used (they are, by construction)
    return n, list(edges)


@st.composite
def _graph(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        n, edges = draw(_tree_plus())
    else:
        n, edges = draw(_cycles())
    perm = draw(st.permutations(list(range(n))))
    order = draw(st.permutations(list(range(len(edges)))))
    out = []
    for i in order:
        a, b = edges[i]
        a, b = perm[a] + 1, perm[b] + 1
        if draw(st.booleans()):
            a, b = b, a
        out.append((a, b))
    return _fmt(n, out)


def inputs():
    return _graph()
