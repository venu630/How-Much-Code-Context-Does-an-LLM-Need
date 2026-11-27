# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3 3\n1 2 3\n1 2 1\n2 3 1\n3 1 4\n",
    "3 3 2\n1 3\n2 3 2\n1 3 6\n1 2 2\n",
    "4 6 3\n2 3 4\n1 2 4\n2 3 3\n4 3 1\n1 4 1\n4 2 2\n3 1 6\n",
    "2 1 2\n2 1\n1 2 100000\n",
    "8 7 8\n8 7 6 5 4 3 2 1\n1 2 100000\n2 3 100000\n3 4 100000\n4 5 100000\n5 6 100000\n6 7 100000\n7 8 100000\n",
    "10 12 8\n1 3 5 7 9 10 2 4\n1 2 1\n2 3 2\n3 4 3\n4 5 4\n5 6 5\n6 7 6\n7 8 7\n8 9 8\n9 10 9\n1 10 1\n3 8 2\n2 9 100000\n",
]


@st.composite
def _gen(draw):
    N = draw(st.one_of(st.integers(2, 10), st.integers(2, 60)))
    labels = draw(st.permutations(list(range(1, N + 1))))
    edges = set()
    for i in range(1, N):
        p = draw(st.integers(0, i - 1))
        a, b = labels[i], labels[p]
        edges.add((min(a, b), max(a, b)))
    max_total = N * (N - 1) // 2
    extra_cap = min(max_total - len(edges), 200 - len(edges))
    if extra_cap > 0:
        k = draw(st.integers(0, extra_cap))
        pairs = draw(st.lists(st.tuples(st.integers(1, N), st.integers(1, N)),
                              min_size=0, max_size=k))
        for a, b in pairs:
            if a != b:
                edges.add((min(a, b), max(a, b)))
    edges = list(edges)
    order = draw(st.permutations(list(range(len(edges)))))
    wmode = draw(st.sampled_from(["small", "big", "any"]))
    if wmode == "small":
        ws = st.integers(1, 10)
    elif wmode == "big":
        ws = st.integers(99990, 100000)
    else:
        ws = st.integers(1, 100000)
    lines = []
    for idx in order:
        a, b = edges[idx]
        if draw(st.booleans()):
            a, b = b, a
        c = draw(ws)
        lines.append("%d %d %d" % (a, b, c))
    R = draw(st.integers(2, min(8, N)))
    rs = draw(st.permutations(list(range(1, N + 1))))[:R]
    out = "%d %d %d\n" % (N, len(edges), R)
    out += " ".join(map(str, rs)) + "\n"
    out += "\n".join(lines) + "\n"
    return out


def inputs():
    return _gen()
