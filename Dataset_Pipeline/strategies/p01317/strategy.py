import hypothesis.strategies as st

SAMPLE = """3 3
1 2 5 L
1 2 7 S
2 3 11 S
3
1 2 3
5 5
1 2 15 L
2 3 10 L
4 5 7 L
1 3 30 S
3 4 100 S
5
1 3 5 4 1
0 0
"""

EXAMPLES = [
    SAMPLE,
    "2 1\n1 2 1 S\n1\n1\n0 0\n",
    "2 1\n1 2 1000 S\n2\n1 2\n0 0\n",
    "2 2\n1 2 5 L\n1 2 3 S\n4\n1 2 1 2\n0 0\n",
    "3 3\n1 2 5 L\n2 3 1 L\n1 3 1 S\n5\n1 2 2 3 1\n0 0\n",
    "4 4\n1 2 10 L\n3 4 10 L\n1 3 50 S\n2 4 1 S\n4\n1 4 2 3\n2 1\n1 2 7 S\n3\n2 1 2\n0 0\n",
    "5 6\n1 2 1 L\n2 3 1 L\n3 4 1 L\n4 5 1 L\n1 5 1 S\n1 3 2 S\n6\n1 5 3 3 2 4\n0 0\n",
]


@st.composite
def dataset(draw):
    n = draw(st.integers(2, 30))
    perm = draw(st.permutations(list(range(1, n + 1))))
    k = draw(st.integers(1, min(n, 5)))
    cuts = sorted(draw(st.lists(st.integers(1, n - 1), min_size=k - 1, max_size=k - 1, unique=True))) if k > 1 else []
    bounds = [0] + cuts + [n]
    islands = [perm[bounds[i]:bounds[i + 1]] for i in range(len(bounds) - 1)]
    tw = st.integers(1, 1000)
    edges = []
    ports = []
    for isl in islands:
        for idx in range(1, len(isl)):
            p = draw(st.integers(0, idx - 1))
            edges.append((isl[idx], isl[p], draw(tw), 'L'))
        ports.append(isl[0])
        for v in isl[1:]:
            if draw(st.integers(0, 3)) == 0:
                ports.append(v)
        extra = draw(st.integers(0, len(isl)))
        if len(isl) >= 2:
            for _ in range(extra):
                a = draw(st.sampled_from(isl))
                b = draw(st.sampled_from(isl))
                if a != b:
                    edges.append((a, b, draw(tw), 'L'))
    ports = draw(st.permutations(ports))
    for idx in range(1, len(ports)):
        p = draw(st.integers(0, idx - 1))
        edges.append((ports[idx], ports[p], draw(tw), 'S'))
    if len(ports) >= 2:
        extra = draw(st.integers(0, len(ports)))
        for _ in range(extra):
            a = draw(st.sampled_from(ports))
            b = draw(st.sampled_from(ports))
            if a != b:
                edges.append((a, b, draw(tw), 'S'))
    if not edges:
        # n>=2 guarantees at least one edge, but be safe
        edges.append((1, 2, 1, 'S'))
    edges = draw(st.permutations(edges))
    r = draw(st.one_of(st.integers(2, 8), st.integers(1, 60)))
    z1 = draw(st.sampled_from(ports))
    rest = draw(st.lists(st.integers(1, n), min_size=r - 1, max_size=r - 1))
    z = [z1] + rest
    lines = ["%d %d" % (n, len(edges))]
    for (a, b, t, s) in edges:
        lines.append("%d %d %d %s" % (a, b, t, s))
    lines.append(str(r))
    lines.append(" ".join(map(str, z)))
    return "\n".join(lines) + "\n"


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=3))
    return "".join(ds) + "0 0\n"


def inputs():
    return _inputs()
