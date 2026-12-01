from hypothesis import strategies as st

EXAMPLES = [
    "3 2 5\n1 2 3\n2 3 3\n2\n3 2\n1 3\n",
    "4 0 1\n1\n2 1\n",
    "2 1 1\n1 2 1\n2\n1 2\n2 1\n",
    "2 1 1\n1 2 2\n1\n1 2\n",
    "5 4 4\n1 2 3\n1 3 5\n1 4 4\n2 5 3\n4\n1 5\n5 1\n3 4\n2 3\n",
    "4 3 10\n1 2 7\n2 3 7\n3 4 7\n3\n1 4\n4 1\n2 4\n",
    "3 3 1000000000\n1 2 1000000000\n2 3 1000000000\n1 3 1\n3\n1 2\n2 3\n3 1\n",
    "4 6 3\n1 2 1\n1 3 2\n1 4 3\n2 3 3\n2 4 2\n3 4 1\n4\n1 4\n2 3\n4 1\n3 2\n",
]


def inputs():
    @st.composite
    def gen(draw):
        n = draw(st.integers(min_value=2, max_value=12))
        pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
        idxs = draw(st.lists(st.integers(min_value=0, max_value=len(pairs) - 1),
                             unique=True, max_size=len(pairs)))
        mode = draw(st.integers(min_value=0, max_value=3))
        if mode == 0:
            L = draw(st.integers(min_value=1, max_value=10))
            cmax = 10
        elif mode == 1:
            L = draw(st.integers(min_value=1, max_value=20))
            cmax = L
        elif mode == 2:
            L = draw(st.integers(min_value=1, max_value=10**9))
            cmax = 10**9
        else:
            L = draw(st.integers(min_value=1, max_value=100))
            cmax = 150
        edges = []
        for k in idxs:
            a, b = pairs[k]
            if draw(st.booleans()):
                a, b = b, a
            c = draw(st.one_of(
                st.integers(min_value=1, max_value=cmax),
                st.sampled_from([L, max(1, L - 1), 1]),
            ))
            edges.append((a, b, c))
        qpairs = [(i, j) for i in range(1, n + 1) for j in range(1, n + 1) if i != j]
        qidx = draw(st.lists(st.integers(min_value=0, max_value=len(qpairs) - 1),
                             unique=True, min_size=1, max_size=min(len(qpairs), 60)))
        lines = [f"{n} {len(edges)} {L}"]
        for a, b, c in edges:
            lines.append(f"{a} {b} {c}")
        lines.append(str(len(qidx)))
        for k in qidx:
            s, t = qpairs[k]
            lines.append(f"{s} {t}")
        return "\n".join(lines) + "\n"
    return gen()
