import hypothesis.strategies as st


def _fmt(n, edges, colors):
    lines = [str(n)]
    for u, v in edges:
        lines.append(f"{u} {v}")
    lines.append(colors)
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5\n1 2\n2 3\n2 4\n4 5\nWBBWW\n",
    "6\n3 1\n4 5\n2 6\n6 1\n3 4\nWWBWBB\n",
    "1\nB\n",
    "1\nW\n",
    "20\n2 19\n5 13\n6 4\n15 6\n12 19\n13 19\n3 11\n8 3\n3 20\n16 13\n7 14\n3 17\n7 8\n10 20\n11 9\n8 18\n8 2\n10 1\n6 13\nWBWBWBBWWWBBWWBBBBBW\n",
    "2\n1 2\nBB\n",
    "2\n1 2\nWB\n",
    "7\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\nBBBWBBB\n",
    "8\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\nWBBBBBBW\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)], "B" * 90 + "W" * 20 + "B" * 90),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "cater", "deep"]))
    parents = []
    for i in range(1, n):
        if shape == "random":
            p = draw(st.integers(0, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "cater":
            k = draw(st.integers(1, 3))
            p = max(0, i - k)
        else:
            p = draw(st.integers(max(0, i - 4), i - 1))
        parents.append(p)
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for i in range(1, n):
        u, v = perm[i], perm[parents[i - 1]]
        if draw(st.booleans()):
            u, v = v, u
        edges.append((u, v))
    if edges:
        edges = draw(st.permutations(edges))
    mode = draw(st.sampled_from(["allB", "allW", "mostB", "half", "mostW"]))
    if mode == "allB":
        colors = "B" * n
    elif mode == "allW":
        colors = "W" * n
    else:
        thr = {"mostB": 8, "half": 5, "mostW": 2}[mode]
        vals = draw(st.lists(st.integers(0, 9), min_size=n, max_size=n))
        colors = "".join("B" if x < thr else "W" for x in vals)
    return _fmt(n, edges, colors)


def inputs():
    return _gen()
