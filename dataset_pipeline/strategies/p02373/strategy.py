import hypothesis.strategies as st


def _build(n, parent, queries):
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[parent[v]].append(v)
    lines = [str(n)]
    for i in range(n):
        lines.append(" ".join([str(len(children[i]))] + [str(c) for c in children[i]]))
    lines.append(str(len(queries)))
    for u, v in queries:
        lines.append(f"{u} {v}")
    return "\n".join(lines) + "\n"


@st.composite
def _tree_input(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    shape = draw(st.sampled_from(["random", "chain", "star", "deep"]))
    labels = [0] + draw(st.permutations(list(range(1, n))))
    parent = [0] * n
    for i in range(1, n):
        if shape == "chain":
            j = i - 1
        elif shape == "star":
            j = 0
        elif shape == "deep":
            j = draw(st.integers(max(0, i - 3), i - 1))
        else:
            j = draw(st.integers(0, i - 1))
        parent[labels[i]] = labels[j]
    q = draw(st.integers(1, 50))
    queries = []
    for _ in range(q):
        u = draw(st.integers(0, n - 1))
        kind = draw(st.integers(0, 3))
        if kind == 0:
            v = u
        elif kind == 1:
            # ancestor of u
            v = u
            steps = draw(st.integers(0, 10))
            for _ in range(steps):
                v = parent[v]
        else:
            v = draw(st.integers(0, n - 1))
        if draw(st.booleans()):
            u, v = v, u
        queries.append((u, v))
    return _build(n, parent, queries)


def inputs():
    return _tree_input()


def _chain(n, rev=False):
    parent = [0] * n
    if rev:
        # chain 0 -> n-1 -> n-2 -> ... -> 1
        order = [0] + list(range(n - 1, 0, -1))
    else:
        order = list(range(n))
    for i in range(1, n):
        parent[order[i]] = order[i - 1]
    return parent, order


_SAMPLE = """8
3 1 2 3
2 4 5
0
0
0
2 6 7
0
0
4
4 6
4 7
4 3
5 2
"""

_p1, _o1 = _chain(200)
_p2, _o2 = _chain(200, rev=True)
_star = [0] * 150
_bin = [0] + [(i - 1) // 2 for i in range(1, 127)]
_mix_order = [0] + [((i * 37) % 199) + 1 for i in range(199)]
_p3 = [0] * 200
for _i in range(1, 200):
    _p3[_mix_order[_i]] = _mix_order[_i - 1]

EXAMPLES = [
    _SAMPLE,
    "1\n0\n1\n0 0\n",
    "2\n1 1\n0\n3\n0 1\n1 1\n1 0\n",
    _build(200, _p1, [(199, 0), (199, 100), (150, 150), (5, 199), (0, 0)]),
    _build(200, _p2, [(1, 199), (1, 2), (100, 50), (0, 1), (199, 199)]),
    _build(150, _star, [(1, 2), (149, 1), (0, 5), (7, 7)]),
    _build(127, _bin, [(126, 125), (64, 126), (63, 1), (100, 30), (0, 126)]),
    _build(200, _p3, [(_mix_order[199], _mix_order[50]), (_mix_order[10], _mix_order[180]), (3, 4)]),
]
