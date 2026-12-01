from hypothesis import strategies as st


def _build(V, edges, f, tl, P, tw, steps):
    lines = [f"{V} {len(edges)}"]
    for (u, v, d, e1, e2) in edges:
        lines.append(f"{u} {v} {d} {e1} {e2}")
    lines.append(" ".join(map(str, f)))
    for row in tl:
        lines.append(" ".join(map(str, row)))
    lines.append(str(P))
    lines.append(str(tw))
    lines.append(str(len(steps)))
    for (jam, cans, news, puts, verdict, achs) in steps:
        lines.append("BROKEN")
        lines.append(" ".join(map(str, jam)))
        lines.append(str(len(cans)))
        for c in cans:
            lines.append(str(c))
        lines.append(str(len(news)))
        for (i, v) in news:
            lines.append(f"{i} {v}")
        lines.append(str(len(puts)))
        for p in puts:
            lines.append(str(p))
        lines.append(verdict)
        lines.append(str(len(achs)))
        for a in achs:
            lines.append(str(a))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    _build(2, [(1, 2, 3, 0, 0)], [1, 2], [[1], [2], [3], [4]], 4, 5, []),
    _build(3, [(1, 2, 2, 5, 1), (2, 3, 4, 2, 5)], [0], [[1, 2], [3], [4], [5]], 8, 3,
           [([0, 0, 0, 0], [], [(1, 2)], [], "OK", [])]),
    _build(4, [(1, 2, 1, 1, 2), (2, 3, 2, 3, 4), (3, 4, 3, 5, 5), (1, 4, 5, 0, 0)],
           [1, 1, 1], [[0], [0], [0], [0]], 12, 2,
           [([0, 1, 0, 0], [1], [(1, 3)], [1], "WAIT 2", [1]),
            ([0, 0, 0, 0], [], [], [], "JAM", [])]),
    _build(1, [], [0], [[0], [0], [0], [0]], 1, 1, []),
    _build(5, [(1, 2, 1, 0, 0), (1, 2, 2, 5, 5), (2, 3, 1, 4, 3), (3, 4, 1, 2, 1), (4, 5, 1, 0, 5)],
           [3, 3], [[1, 1], [2, 2], [3, 3], [4, 4]], 20, 10,
           [([1, 0, 0, 0], [], [(1, 5), (2, 4)], [2], "OK", [1, 2]),
            ([0, 0, 0, 1], [], [], [], "OK", [])]),
    _build(2, [(2, 1, 7, 5, 5)], [5], [[9], [9], [9], [9]], 100, 1,
           [([0, 0, 0, 0], [], [], [], "OK", [])]),
]


@st.composite
def _gen(draw):
    V = draw(st.integers(min_value=1, max_value=15))
    if V >= 2:
        E = draw(st.integers(min_value=0, max_value=30))
        if draw(st.integers(min_value=0, max_value=4)) > 0 and E == 0:
            E = 1
    else:
        E = 0
    edges = []
    for _ in range(E):
        u = draw(st.integers(min_value=1, max_value=V))
        v = draw(st.integers(min_value=1, max_value=V).filter(lambda x: x != u))
        d = draw(st.integers(min_value=1, max_value=20))
        e1 = draw(st.integers(min_value=0, max_value=5))
        e2 = draw(st.integers(min_value=0, max_value=5))
        edges.append((u, v, d, e1, e2))
    small = st.integers(min_value=0, max_value=20)
    f = draw(st.lists(small, min_size=1, max_size=5))
    tl = [draw(st.lists(small, min_size=1, max_size=5)) for _ in range(4)]
    P = draw(st.integers(min_value=0, max_value=100))
    tw = draw(st.integers(min_value=0, max_value=100))
    T = draw(st.integers(min_value=0, max_value=6))
    steps = []
    for _ in range(T):
        k = draw(st.integers(min_value=0, max_value=4))
        jam = [0, 0, 0, 0]
        if k > 0:
            jam[k - 1] = 1
        cans = draw(st.lists(st.integers(min_value=1, max_value=50), max_size=3))
        news = draw(st.lists(st.tuples(st.integers(min_value=1, max_value=50),
                                       st.integers(min_value=1, max_value=V)), max_size=3))
        puts = draw(st.lists(st.integers(min_value=1, max_value=50), max_size=3))
        verdict = draw(st.sampled_from(["OK", "JAM", "WAIT 1", "WAIT 5"]))
        achs = draw(st.lists(st.integers(min_value=1, max_value=50), max_size=3))
        steps.append((jam, cans, news, puts, verdict, achs))
    return _build(V, edges, f, tl, P, tw, steps)


def inputs():
    return _gen()
