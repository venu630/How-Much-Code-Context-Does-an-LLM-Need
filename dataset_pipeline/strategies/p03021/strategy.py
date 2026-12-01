import hypothesis.strategies as st


def _fmt(n, s, edges):
    lines = [str(n), s] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


def _path_edges(n):
    return [(i, i + 1) for i in range(1, n)]


EXAMPLES = [
    "7\n0010101\n1 2\n2 3\n1 4\n4 5\n1 6\n6 7\n",
    "7\n0010110\n1 2\n2 3\n1 4\n4 5\n1 6\n6 7\n",
    "2\n01\n1 2\n",
    "2\n11\n1 2\n",
    _fmt(5, "00011", _path_edges(5)),
    _fmt(6, "001101", _path_edges(6)),
    _fmt(8, "01111111", [(1, i) for i in range(2, 9)]),
    _fmt(200, "1" * 200, _path_edges(200)),
    _fmt(200, "".join("1" if i % 3 != 1 else "0" for i in range(200)),
         [(i // 2, i) for i in range(2, 201)]),
    _fmt(9, "000100011", [(1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (6, 7), (1, 8), (8, 9)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 40), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "binary", "broom"]))
    parents = []
    for i in range(1, n):
        if shape == "random":
            p = draw(st.integers(0, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "binary":
            p = (i - 1) // 2
        elif shape == "broom":
            half = max(1, n // 2)
            p = i - 1 if i < half else half - 1
        else:  # caterpillar
            spine = max(1, n // 3)
            p = i - 1 if i < spine else draw(st.integers(0, spine - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p], perm[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges))
    dens = draw(st.sampled_from([0.1, 0.3, 0.5, 0.8, 1.0]))
    bits = draw(st.lists(st.integers(0, 99), min_size=n, max_size=n))
    s = ["1" if b < dens * 100 else "0" for b in bits]
    if "1" not in s:
        s[draw(st.integers(0, n - 1))] = "1"
    return _fmt(n, "".join(s), edges)


def inputs():
    return _gen()
