from hypothesis import strategies as st

def _fmt(n, edges):
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"

def _path(n):
    return [(i, i + 1) for i in range(1, n)]

def _star(n):
    return [(1, i) for i in range(2, n + 1)]

def _binary(n):
    return [(i // 2, i) for i in range(2, n + 1)]

def _caterpillar(n):
    edges = []
    spine = list(range(1, n // 2 + 1))
    for i in range(1, len(spine)):
        edges.append((spine[i - 1], spine[i]))
    nxt = len(spine) + 1
    j = 0
    while nxt <= n:
        edges.append((spine[j % len(spine)], nxt))
        nxt += 1
        j += 1
    return edges

EXAMPLES = [
    "4\n1 2\n2 3\n2 4\n",
    "4\n1 2\n2 4\n4 3\n",
    "2\n1 2\n",
    "3\n1 2\n1 3\n",
    _fmt(200, _path(200)),
    _fmt(200, _star(200)),
    _fmt(150, _binary(150)),
    _fmt(100, _caterpillar(100)),
    _fmt(5, [(1, 3), (3, 5), (5, 2), (5, 4)]),
]

@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "random", "path", "star", "cat", "binary", "broom"]))
    # parent[i] for nodes 2..n in canonical labels (parent < child)
    parent = {}
    for i in range(2, n + 1):
        if shape == "random":
            p = draw(st.integers(1, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 1
        elif shape == "binary":
            p = i // 2
        elif shape == "cat":
            p = draw(st.integers(max(1, i - 2), i - 1))
        else:  # broom
            half = max(2, n // 2)
            p = i - 1 if i <= half else draw(st.integers(1, half))
        parent[i] = p
    others = list(range(2, n + 1))
    perm = draw(st.permutations(others))
    label = {1: 1}
    for orig, new in zip(others, perm):
        label[orig] = new
    edges = [(label[parent[i]], label[i]) for i in range(2, n + 1)]
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[k] for k in order]
    return _fmt(n, edges)

def inputs():
    return _tree()
