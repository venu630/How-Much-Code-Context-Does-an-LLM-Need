# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(V, r, edges):
    lines = [f"{V} {len(edges)} {r}"]
    for s, t, d in edges:
        lines.append(f"{s} {t} {d}")
    return "\n".join(lines) + "\n"


def _chain(n, w):
    return [(i, i + 1, w) for i in range(n - 1)]


def _complete(n, w):
    return [(i, j, (i * 7 + j * 13) % (w + 1)) for i in range(n) for j in range(n) if i != j]


EXAMPLES = [
    "4 5 0\n0 1 1\n0 2 4\n1 2 2\n2 3 1\n1 3 5\n",
    "4 6 1\n0 1 1\n0 2 4\n2 0 1\n1 2 2\n3 1 1\n3 2 5\n",
    "1 0 0\n",
    "3 0 2\n",
    "2 2 0\n0 1 0\n1 0 0\n",
    "3 3 0\n0 1 10000\n1 2 10000\n0 2 10000\n",
    _fmt(150, 0, _chain(150, 10000)),
    _fmt(14, 5, _complete(14, 10000)),
    "5 4 4\n0 1 3\n1 2 3\n2 3 3\n3 4 3\n",
]


@st.composite
def _graph(draw):
    V = draw(st.integers(min_value=1, max_value=40))
    r = draw(st.integers(min_value=0, max_value=V - 1))
    total = V * (V - 1)
    max_e = min(200, total)
    if max_e == 0:
        idxs = []
    else:
        idxs = draw(st.lists(st.integers(min_value=0, max_value=total - 1),
                             unique=True, max_size=max_e))
    small = draw(st.booleans())
    wstrat = st.integers(min_value=0, max_value=3) if small else st.integers(min_value=0, max_value=10000)
    edges = []
    for k in idxs:
        s = k // (V - 1)
        tp = k % (V - 1)
        t = tp if tp < s else tp + 1
        d = draw(wstrat)
        edges.append((s, t, d))
    return _fmt(V, r, edges)


def inputs():
    return _graph()
