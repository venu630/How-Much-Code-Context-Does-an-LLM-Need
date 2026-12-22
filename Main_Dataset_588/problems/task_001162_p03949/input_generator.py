import hypothesis.strategies as st


def _fmt(n, edges, assigns):
    lines = [str(n)]
    for a, b in edges:
        lines.append(f"{a} {b}")
    lines.append(str(len(assigns)))
    for v, p in assigns:
        lines.append(f"{v} {p}")
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))

    # Parent of vertex i (i >= 1), always an earlier vertex.
    parents = [None]
    for i in range(1, n):
        if shape == "path":
            parents.append(i - 1)
        elif shape == "star":
            parents.append(0)
        elif shape == "caterpillar":
            parents.append(max(0, i - 2) if i % 2 == 0 else i - 1)
        else:
            parents.append(draw(st.integers(min_value=0, max_value=i - 1)))

    # Relabel vertices with a random permutation of 1..n.
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for i in range(1, n):
        a, b = perm[i], perm[parents[i]]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[j] for j in order]

    k = draw(st.integers(min_value=1, max_value=n))
    chosen = draw(st.permutations(list(range(n))))[:k]

    mode = draw(st.sampled_from(["consistent", "consistent", "perturb", "random", "smallrandom"]))
    if mode in ("consistent", "perturb"):
        # Values that change by exactly 1 along every edge, so the answer is Yes.
        base = draw(st.integers(min_value=0, max_value=100000))
        f = [0] * n
        f[0] = base
        for i in range(1, n):
            f[i] = f[parents[i]] + draw(st.sampled_from([-1, 1]))
        lo = min(f)
        hi = max(f)
        if lo < 0:
            f = [x - lo for x in f]
        elif hi > 100000:
            f = [x - (hi - 100000) for x in f]
        vals = [f[v] for v in chosen]
        if mode == "perturb" and k >= 1:
            # Change one written value to try to break the assignment.
            j = draw(st.integers(min_value=0, max_value=k - 1))
            delta = draw(st.sampled_from([1, 2, -1, -2, 3, 10]))
            vals[j] = min(100000, max(0, vals[j] + delta))
    elif mode == "smallrandom":
        vals = [draw(st.integers(min_value=0, max_value=6)) for _ in chosen]
    else:
        vals = [draw(st.integers(min_value=0, max_value=100000)) for _ in chosen]

    assigns = [(perm[v], p) for v, p in zip(chosen, vals)]
    return _fmt(n, edges, assigns)


def inputs():
    return _gen()


EXAMPLES = [
    "5\n1 2\n3 1\n4 3\n3 5\n2\n2 6\n5 7\n",
    "5\n1 2\n3 1\n4 3\n3 5\n3\n2 6\n4 3\n5 7\n",
    "4\n1 2\n2 3\n3 4\n1\n1 0\n",
    "1\n1\n1 100000\n",
    "2\n1 2\n2\n1 5\n2 5\n",
    "3\n1 2\n1 3\n2\n2 0\n3 4\n",
    "5\n1 2\n1 3\n1 4\n1 5\n4\n2 10\n3 10\n4 12\n5 8\n",
    "4\n1 2\n2 3\n3 4\n2\n1 0\n4 5\n",
    "6\n1 2\n2 3\n3 4\n4 5\n5 6\n2\n1 0\n6 1\n",
]
