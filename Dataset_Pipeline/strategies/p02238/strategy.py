import hypothesis.strategies as st


def _fmt(n, adj):
    lines = [str(n)]
    for u in range(1, n + 1):
        vs = sorted(set(adj.get(u, [])))
        lines.append(" ".join(map(str, [u, len(vs)] + vs)))
    return "\n".join(lines) + "\n"


# Sample input
_ex1 = "4\n1 1 2\n2 1 4\n3 0\n4 1 3\n"

# Sample input 2
_ex2 = "6\n1 2 2 3\n2 2 3 4\n3 1 5\n4 1 6\n5 1 6\n6 0\n"

# Smallest graph: one vertex, no edges
_ex3 = "1\n1 0\n"

# Five isolated vertices
_ex4 = _fmt(5, {})

# Long chain 1 -> 2 -> ... -> 100
_ex5 = _fmt(100, {i: [i + 1] for i in range(1, 100)})

# Complete directed graph on 10 vertices
_ex6 = _fmt(10, {u: [v for v in range(1, 11) if v != u] for u in range(1, 11)})

# Reverse chain 100 -> 99 -> ... -> 1
_ex7 = _fmt(100, {i: [i - 1] for i in range(2, 101)})

# Several disconnected components
_ex8 = _fmt(8, {1: [2], 2: [1], 4: [5, 6], 6: [4], 7: [3]})

EXAMPLES = [_ex1, _ex2, _ex3, _ex4, _ex5, _ex6, _ex7, _ex8]


@st.composite
def _graph(draw):
    mode = draw(st.sampled_from(["small", "medium", "large", "sparse", "dense"]))
    if mode == "small":
        n = draw(st.integers(1, 6))
    elif mode == "medium":
        n = draw(st.integers(1, 30))
    else:
        n = draw(st.integers(1, 100))

    if mode == "dense":
        p = draw(st.sampled_from([0.3, 0.5, 0.8]))
        p = p if n <= 20 else min(p, 4.0 / n)
    elif mode == "sparse":
        p = draw(st.sampled_from([0.0, 0.5 / max(n, 1), 1.0 / max(n, 1)]))
    else:
        p = draw(st.sampled_from([0.0, 0.1, 0.3, 2.0 / max(n, 1)]))
    thr = int(p * 1000)

    adj = {}
    total = 0
    for u in range(1, n + 1):
        vs = []
        if thr > 0 and n > 1:
            if n <= 20:
                for v in range(1, n + 1):
                    if v == u:
                        continue
                    if draw(st.integers(0, 999)) < thr and total < 1500:
                        vs.append(v)
                        total += 1
            else:
                k = draw(st.integers(0, min(n - 1, max(1, int(p * n * 2)), 8)))
                cand = draw(st.lists(
                    st.integers(1, n).filter(lambda x, u=u: x != u),
                    min_size=k, max_size=k, unique=True))
                vs = cand
                total += len(vs)
        adj[u] = vs
    return _fmt(n, adj)


def inputs():
    return _graph()
