import hypothesis.strategies as st


def _chain_example(n):
    lines = []
    for i in range(n - 1):
        lines.append(f"{i} {i+1} 10000")
        lines.append(f"{i+1} {i} 0")
    return f"{n} {len(lines)} 0\n" + "\n".join(lines) + "\n"


def _cycle_ring_example(n, root):
    # root connects to every vertex expensively; ring among others cheap
    lines = []
    others = [v for v in range(n) if v != root]
    for v in others:
        lines.append(f"{root} {v} 10000")
    for i in range(len(others)):
        a = others[i]
        b = others[(i + 1) % len(others)]
        lines.append(f"{a} {b} {i % 3}")
    return f"{n} {len(lines)} {root}\n" + "\n".join(lines) + "\n"


EXAMPLES = [
    "4 6 0\n0 1 3\n0 2 2\n2 0 1\n2 3 1\n3 0 1\n3 1 5\n",
    "6 10 0\n0 2 7\n0 1 1\n0 3 5\n1 4 9\n2 1 6\n1 3 2\n3 4 3\n4 2 2\n2 5 8\n3 5 3\n",
    "1 0 0\n",
    "2 2 0\n0 1 5\n1 0 1\n",
    "3 4 2\n2 0 10000\n0 1 0\n1 0 0\n2 1 10000\n",
    "5 8 1\n1 0 9\n0 2 1\n2 3 1\n3 0 1\n3 4 2\n4 3 0\n2 0 0\n1 4 7\n",
    _chain_example(100),
    _cycle_ring_example(30, 7),
    "3 4 0\n0 1 5\n0 1 3\n1 2 0\n2 1 0\n",
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    r = draw(st.integers(min_value=0, max_value=n - 1))
    others = [v for v in range(n) if v != r]
    perm = draw(st.permutations(others)) if others else []
    order = [r] + list(perm)
    wmode = draw(st.sampled_from(["small", "full", "heavytree"]))

    def wt(tree):
        if wmode == "small":
            return draw(st.integers(min_value=0, max_value=5))
        if wmode == "full":
            return draw(st.integers(min_value=0, max_value=10000))
        if tree:
            return draw(st.integers(min_value=5000, max_value=10000))
        return draw(st.integers(min_value=0, max_value=100))

    edges = []
    for i in range(1, n):
        j = draw(st.integers(min_value=0, max_value=i - 1))
        edges.append((order[j], order[i], wt(True)))

    if n >= 2:
        k = draw(st.integers(min_value=0, max_value=min(150, 4 * n)))
        for _ in range(k):
            kind = draw(st.integers(min_value=0, max_value=2))
            if kind == 0:
                # back edge (creates cycles with tree)
                i = draw(st.integers(min_value=1, max_value=n - 1))
                j = draw(st.integers(min_value=0, max_value=n - 1))
                if i == j:
                    continue
                s, t = order[i], order[j]
            else:
                s = draw(st.integers(min_value=0, max_value=n - 1))
                t = draw(st.integers(min_value=0, max_value=n - 1))
                if s == t:
                    continue
            edges.append((s, t, wt(False)))

    edges = draw(st.permutations(edges)) if edges else []
    lines = [f"{n} {len(edges)} {r}"]
    for s, t, w in edges:
        lines.append(f"{s} {t} {w}")
    return "\n".join(lines) + "\n"


def inputs():
    return _graph()
