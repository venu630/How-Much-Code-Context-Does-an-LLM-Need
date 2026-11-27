import hypothesis.strategies as st


def _format(n, children, queries):
    lines = [str(n)]
    for i in range(n):
        ch = children[i]
        lines.append(" ".join([str(len(ch))] + [str(c) for c in ch]))
    lines.append(str(len(queries)))
    for q in queries:
        lines.append(" ".join(map(str, q)))
    return "\n".join(lines) + "\n"


def _children_from_parents(n, par, label):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[label[par[i]]].append(label[i])
    return children


@st.composite
def _tree_input(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 60), st.integers(100, 200)))
    shape = draw(st.sampled_from(["random", "chain", "star", "binary", "caterpillar", "deep_branch"]))
    par = [-1] * n
    for i in range(1, n):
        if shape == "random":
            par[i] = draw(st.integers(0, i - 1))
        elif shape == "chain":
            par[i] = i - 1
        elif shape == "star":
            par[i] = 0
        elif shape == "binary":
            par[i] = (i - 1) // 2
        elif shape == "caterpillar":
            if i % 2 == 1:
                par[i] = max(0, i - 2)
            else:
                par[i] = i - 1
        else:
            # several chains hanging from root
            k = 3
            par[i] = 0 if i <= k else i - k
    relabel = draw(st.booleans())
    if relabel:
        perm = draw(st.permutations(list(range(1, n))))
        label = [0] + list(perm)
    else:
        label = list(range(n))
    children = _children_from_parents(n, par, label)
    for i in range(n):
        if draw(st.booleans()):
            children[i] = draw(st.permutations(children[i])) if len(children[i]) <= 8 else children[i][::-1]
    q = draw(st.integers(2, 150))
    queries = []
    for _ in range(q):
        t = draw(st.integers(0, 1))
        node = draw(st.integers(1, n - 1))
        if t == 0:
            w = draw(st.one_of(st.integers(1, 10000), st.sampled_from([1, 10000])))
            queries.append((0, node, w))
        else:
            queries.append((1, node))
    return _format(n, children, queries)


def inputs():
    return _tree_input()


def _chain(n):
    children = [[i + 1] for i in range(n - 1)] + [[]]
    qs = [(0, n - 1, 10000), (1, 1), (1, n - 1), (0, n // 2, 1), (1, n // 2), (1, n - 1)]
    return _format(n, children, qs)


def _star(n):
    children = [list(range(1, n))] + [[] for _ in range(n - 1)]
    qs = [(0, i, 10000) for i in range(1, 6)] + [(1, i) for i in range(1, 6)]
    return _format(n, children, qs)


def _binary(n):
    children = [[c for c in (2 * i + 1, 2 * i + 2) if c < n] for i in range(n)]
    qs = [(0, n - 1, 7), (1, n - 1), (0, 1, 3), (1, 3), (1, 2), (0, 2, 9999), (1, n - 2)]
    return _format(n, children, qs)


EXAMPLES = [
    "6\n2 1 2\n2 3 5\n0\n0\n0\n1 4\n7\n1 1\n0 3 10\n1 2\n0 4 20\n1 3\n0 5 40\n1 4\n",
    "4\n1 1\n1 2\n1 3\n0\n6\n0 3 1000\n0 2 1000\n0 1 1000\n1 1\n1 2\n1 3\n",
    "2\n1 1\n0\n2\n0 1 10000\n1 1\n",
    "2\n1 1\n0\n2\n1 1\n1 1\n",
    _chain(200),
    _star(200),
    _binary(127),
    "5\n2 4 2\n0\n1 3\n1 1\n0\n5\n0 1 5\n1 3\n1 4\n0 4 2\n1 1\n",
]
