import hypothesis.strategies as st

EXAMPLES = [
    "6 7\n1 4\n5 2\n3 0\n5 5\n4 1\n0 3\n4 2\n",
    "1 1\n0 0\n",
    "2 1\n0 1\n",
    "3 3\n0 1\n1 2\n2 0\n",
    "4 4\n0 1\n0 1\n1 0\n2 3\n",
    "5 4\n4 3\n3 2\n2 1\n1 0\n",
    "3 2\n2 2\n2 2\n",
    "200 200\n" + "".join(f"{i} {(i+1)%200}\n" for i in range(200)),
    "150 199\n" + "".join(f"{i} {i+1}\n" for i in range(149)) + "".join(f"{(7*i)%150} {(13*i+5)%150}\n" for i in range(50)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 150))
    mode = draw(st.sampled_from(["random", "chain", "cycles", "dag", "dense_small"]))
    edges = []
    if mode == "random":
        m = draw(st.integers(1, 200))
        for _ in range(m):
            edges.append((draw(st.integers(0, n - 1)), draw(st.integers(0, n - 1))))
    elif mode == "chain":
        perm = draw(st.permutations(list(range(n))))
        for i in range(n - 1):
            edges.append((perm[i], perm[i + 1]))
        if draw(st.booleans()) and n > 1:
            edges.append((perm[-1], perm[draw(st.integers(0, n - 1))]))
        extra = draw(st.integers(0, 20))
        for _ in range(extra):
            edges.append((draw(st.integers(0, n - 1)), draw(st.integers(0, n - 1))))
    elif mode == "cycles":
        perm = draw(st.permutations(list(range(n))))
        i = 0
        while i < n:
            k = draw(st.integers(1, 10))
            grp = perm[i:i + k]
            for j in range(len(grp)):
                edges.append((grp[j], grp[(j + 1) % len(grp)]))
            i += k
        extra = draw(st.integers(0, 30))
        for _ in range(extra):
            edges.append((draw(st.integers(0, n - 1)), draw(st.integers(0, n - 1))))
    elif mode == "dag":
        m = draw(st.integers(1, 200))
        for _ in range(m):
            a = draw(st.integers(0, n - 1))
            b = draw(st.integers(a, n - 1))
            edges.append((a, b))
    else:
        n = draw(st.integers(1, 6))
        m = draw(st.integers(1, 30))
        for _ in range(m):
            edges.append((draw(st.integers(0, n - 1)), draw(st.integers(0, n - 1))))
    if not edges:
        edges.append((0, 0))
    edges = edges[:200]
    if draw(st.booleans()):
        edges = draw(st.permutations(edges))
    lines = [f"{n} {len(edges)}"] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
