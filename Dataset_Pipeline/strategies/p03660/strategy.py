from hypothesis import strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join("%d %d\n" % (a, b) for a, b in edges)


EXAMPLES = [
    "2\n1 2\n",
    "2\n2 1\n",
    "7\n3 6\n1 2\n3 1\n7 4\n5 7\n1 4\n",
    "4\n1 4\n4 2\n2 3\n",
    "3\n1 2\n2 3\n",
    "3\n3 2\n2 1\n",
    "6\n2 1\n2 3\n2 4\n5 2\n6 2\n",
    "5\n1 5\n1 2\n2 3\n3 4\n",
    "200\n1 200\n" + "".join("%d %d\n" % (i, i + 1) for i in range(1, 199)),
    "200\n1 100\n200 100\n" + "".join("%d %d\n" % (i, i + 1) for i in range(100, 199) if i + 1 != 200 and i != 199) .replace("199 200\n", "") if False else
    "200\n1 100\n100 200\n" + "".join("%d %d\n" % (200, i) for i in range(101, 200)) + "".join("%d %d\n" % (i, 1) for i in range(2, 100)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    if n == 2:
        D = 1
    else:
        D = draw(st.sampled_from([1, 2]))
    edges = []
    present = [1, n]
    if D == 1:
        edges.append((1, n))
        others = list(range(2, n))
    else:
        mid = draw(st.integers(min_value=2, max_value=n - 1))
        edges.append((1, mid))
        edges.append((mid, n))
        present.append(mid)
        others = [v for v in range(2, n) if v != mid]
    if others:
        others = draw(st.permutations(others))
    mode = draw(st.sampled_from(["random", "chain", "star"]))
    for v in others:
        if mode == "chain":
            p = present[-1] if draw(st.integers(0, 4)) else present[draw(st.integers(0, len(present) - 1))]
        elif mode == "star":
            p = present[draw(st.integers(0, min(2, len(present) - 1)))]
        else:
            p = present[draw(st.integers(0, len(present) - 1))]
        edges.append((p, v))
        present.append(v)
    order = draw(st.permutations(list(range(len(edges)))))
    out = []
    for i in order:
        a, b = edges[i]
        if draw(st.booleans()):
            a, b = b, a
        out.append((a, b))
    return _fmt(n, out)


def inputs():
    return _gen()
