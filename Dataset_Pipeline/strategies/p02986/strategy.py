from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n1 2 1 10\n1 3 2 20\n2 4 4 30\n5 2 1 40\n1 100 1 4\n1 100 1 5\n3 1000 3 4\n",
    "2 1\n1 2 1 1\n1 10000 1 2\n",
    "2 2\n2 1 1 10000\n1 1 1 2\n1 10000 1 2\n",
    "4 3\n1 2 1 5\n2 3 1 7\n3 4 2 9\n1 3 1 4\n2 100 2 4\n3 50 1 3\n",
    "5 4\n1 2 1 3\n1 3 1 4\n1 4 2 5\n1 5 3 6\n1 1 2 3\n2 9 4 5\n3 10000 1 5\n4 7 2 5\n",
    "6 3\n6 5 5 1\n5 4 4 2\n4 3 3 3\n3 2 2 4\n2 1 1 5\n1 10000 1 6\n3 1 2 5\n5 2 5 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 150))
    kind = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))
    parents = []
    for i in range(1, n):
        if kind == "path":
            p = i - 1
        elif kind == "star":
            p = 0
        elif kind == "caterpillar":
            p = i - 1 if i % 2 == 1 else max(0, i - 2)
        else:
            p = draw(st.integers(0, i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    ncol = draw(st.integers(1, n - 1))
    smallw = draw(st.booleans())
    lines = []
    edges = []
    for p, i in parents:
        a, b = perm[p], perm[i]
        if draw(st.booleans()):
            a, b = b, a
        c = draw(st.integers(1, ncol))
        d = draw(st.integers(1, 10 if smallw else 10000))
        edges.append(f"{a} {b} {c} {d}")
    q = draw(st.integers(1, 150))
    qs = []
    for _ in range(q):
        if draw(st.integers(0, 3)) == 0:
            x = draw(st.integers(1, n - 1))
        else:
            x = draw(st.integers(1, ncol))
        y = draw(st.integers(1, 10000))
        u = draw(st.integers(1, n - 1))
        v = draw(st.integers(u + 1, n))
        qs.append(f"{x} {y} {u} {v}")
    lines.append(f"{n} {q}")
    lines.extend(edges)
    lines.extend(qs)
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
