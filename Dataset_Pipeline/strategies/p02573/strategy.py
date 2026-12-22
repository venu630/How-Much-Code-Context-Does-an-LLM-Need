import hypothesis.strategies as st

EXAMPLES = [
    "5 3\n1 2\n3 4\n5 1\n",
    "4 10\n1 2\n2 1\n1 2\n2 1\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    "10 4\n3 1\n4 1\n5 9\n2 6\n",
    "2 0\n",
    "2 1\n1 2\n",
    "2 3\n2 1\n1 2\n2 1\n",
    "200 199\n" + "".join(f"{i} {i+1}\n" for i in range(1, 200)),
    "200 199\n" + "".join(f"1 {i}\n" for i in range(2, 201)),
    "200 0\n",
    "6 3\n1 2\n3 4\n5 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.sampled_from(["random", "cluster", "star", "path", "zero", "random", "cluster"]))
    edges = []
    if mode == "zero":
        pass
    elif mode == "random":
        m = draw(st.integers(1, 200))
        for _ in range(m):
            a = draw(st.integers(1, n))
            b = draw(st.integers(1, n - 1))
            if b >= a:
                b += 1
            edges.append((a, b))
    elif mode == "cluster":
        k = draw(st.integers(2, min(n, 10)))
        m = draw(st.integers(1, 200))
        for _ in range(m):
            a = draw(st.integers(1, k))
            b = draw(st.integers(1, k - 1))
            if b >= a:
                b += 1
            edges.append((a, b))
    elif mode == "star":
        c = draw(st.integers(1, n))
        others = [i for i in range(1, n + 1) if i != c]
        cnt = draw(st.integers(1, len(others)))
        for o in others[:cnt]:
            if draw(st.booleans()):
                edges.append((c, o))
            else:
                edges.append((o, c))
    else:  # path
        perm = draw(st.permutations(list(range(1, n + 1))))
        L = draw(st.integers(2, n))
        for i in range(L - 1):
            edges.append((perm[i], perm[i + 1]))
    edges = edges[:200]
    lines = [f"{n} {len(edges)}"] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
