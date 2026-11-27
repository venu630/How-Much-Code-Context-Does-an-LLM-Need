import hypothesis.strategies as st

SAMPLE = """2 1 1
1 2 no
2 1 no
3 2 1
1 1 yes
2 2 yes
3 3 yes
2 2 1
1 2 yes
2 3 no
5 4 3
1 2 yes
1 3 no
4 5 yes
5 6 yes
6 7 no
0 0 0
"""


def _chain_example(p1, p2):
    # Divine members are 1..p1, devilish members are p1+1..p1+p2.
    # Ask (i, i+1) for each neighbour pair, so everyone ends up connected.
    M = p1 + p2
    lines = []
    for i in range(1, M):
        di = i <= p1
        dj = (i + 1) <= p1
        lines.append("%d %d %s" % (i, i + 1, "yes" if di == dj else "no"))
    return "%d %d %d\n" % (len(lines), p1, p2) + "".join(l + "\n" for l in lines) + "0 0 0\n"


EXAMPLES = [
    SAMPLE,
    "0 1 0\n0 0 0\n",
    "0 0 1\n0 0 0\n",
    "1 1 0\n1 1 yes\n0 0 0\n",
    "1 0 1\n1 1 yes\n0 0 0\n",
    "2 1 1\n1 2 no\n1 1 yes\n0 0 0\n",
    _chain_example(30, 25),
    _chain_example(1, 40),
    "3 2 2\n1 2 yes\n3 4 yes\n1 3 no\n2 2 1\n1 2 yes\n1 3 no\n0 0 0\n",
]


@st.composite
def _dataset(draw):
    small = draw(st.booleans())
    hi = 6 if small else 40
    p1 = draw(st.integers(0, hi))
    p2 = draw(st.integers(0, hi))
    if p1 + p2 == 0:
        if draw(st.booleans()):
            p1 = 1
        else:
            p2 = 1
    M = p1 + p2

    # perm[i] is the identity of the i-th person; the first p1 entries are divine.
    perm = draw(st.permutations(list(range(1, M + 1))))
    divine = set(perm[:p1])

    mode = draw(st.sampled_from(["random", "chain", "sparse"]))
    edges = []
    if mode == "chain" and M >= 2:
        order = draw(st.permutations(list(range(1, M + 1))))
        for i in range(len(order) - 1):
            a, b = order[i], order[i + 1]
            if draw(st.booleans()):
                a, b = b, a
            edges.append((a, b))
        extra = draw(st.integers(0, 10))
        for _ in range(extra):
            edges.append((draw(st.integers(1, M)), draw(st.integers(1, M))))
    else:
        cap = 80 if mode == "random" else max(1, M // 3)
        n = draw(st.integers(0, cap))
        for _ in range(n):
            edges.append((draw(st.integers(1, M)), draw(st.integers(1, M))))

    edges = draw(st.permutations(edges)) if edges else edges
    lines = []
    for x, y in edges:
        ans = "yes" if ((x in divine) == (y in divine)) else "no"
        lines.append("%d %d %s\n" % (x, y, ans))
    return "%d %d %d\n" % (len(lines), p1, p2) + "".join(lines)


@st.composite
def _full(draw):
    k = draw(st.integers(1, 4))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0 0 0\n"


def inputs():
    return _full()
