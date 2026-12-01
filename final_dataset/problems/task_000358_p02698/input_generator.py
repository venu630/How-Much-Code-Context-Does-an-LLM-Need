import hypothesis.strategies as st


def _fmt(n, a, edges):
    lines = [str(n), " ".join(map(str, a))]
    for u, v in edges:
        lines.append("%d %d" % (u, v))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "10\n1 2 5 3 4 6 7 3 2 4\n1 2\n2 3\n3 4\n4 5\n3 6\n6 7\n1 8\n8 9\n9 10\n",
    "2\n1 1\n1 2\n",
    "2\n1000000000 1\n2 1\n",
    "2\n1 1000000000\n1 2\n",
    "5\n1 2 3 4 5\n1 2\n2 3\n3 4\n4 5\n",
    "5\n5 4 3 2 1\n1 2\n1 3\n1 4\n1 5\n",
    "6\n3 3 3 3 3 3\n2 1\n3 2\n4 2\n5 4\n6 5\n",
    "7\n4 1 7 2 9 3 5\n3 1\n2 3\n4 2\n5 1\n6 5\n7 6\n",
    _fmt(200, [i + 1 for i in range(200)], [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, [10**9 - i for i in range(200)], [(1, i) for i in range(2, 201)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    vmode = draw(st.sampled_from(["small", "mid", "big", "inc", "dec"]))
    if vmode == "small":
        a = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    elif vmode == "mid":
        a = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    elif vmode == "big":
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif vmode == "inc":
        a = [i + 1 for i in range(n)]
    else:
        a = [10**9 - i for i in range(n)]

    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "deep"]))
    parents = []
    for i in range(1, n):
        if shape == "random":
            p = draw(st.integers(0, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            p = draw(st.integers(max(0, i - 2), i - 1))
        else:
            p = draw(st.integers(max(0, i - 3), i - 1))
        parents.append((p, i))

    relabel = draw(st.booleans())
    if relabel:
        perm = draw(st.permutations(list(range(1, n + 1))))
    else:
        perm = list(range(1, n + 1))
    edges = []
    for p, c in parents:
        u, v = perm[p], perm[c]
        if draw(st.booleans()):
            u, v = v, u
        edges.append((u, v))
    if relabel:
        edges = draw(st.permutations(edges))
    return _fmt(n, a, edges)


def inputs():
    return _gen()
