# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(V, edges):
    lines = [f"{V} {len(edges)}"]
    for s, t, d in edges:
        lines.append(f"{s} {t} {d}")
    return "\n".join(lines) + "\n"


def _pair(idx, V):
    s = idx // (V - 1)
    r = idx % (V - 1)
    t = r if r < s else r + 1
    return s, t


@st.composite
def _graph(draw):
    V = draw(st.one_of(st.integers(1, 6), st.integers(1, 20), st.integers(1, 60)))
    mode = draw(st.sampled_from(["nonneg", "mixed", "full", "dag"]))
    if V == 1:
        return _fmt(1, [])
    total = V * (V - 1)
    maxe = min(total, 200)
    idxs = draw(st.lists(st.integers(0, total - 1), max_size=maxe, unique=True))
    pairs = [_pair(i, V) for i in idxs]
    if mode == "dag":
        seen = set()
        np_ = []
        for s, t in pairs:
            if s > t:
                s, t = t, s
            if (s, t) not in seen:
                seen.add((s, t))
                np_.append((s, t))
        pairs = np_
    if mode == "nonneg":
        w = st.integers(0, 20)
    elif mode == "mixed":
        w = st.integers(-10, 20)
    elif mode == "full":
        w = st.integers(-2 * 10**7, 2 * 10**7)
    else:
        w = st.one_of(st.integers(-20, 20), st.integers(-2 * 10**7, 2 * 10**7))
    edges = [(s, t, draw(w)) for s, t in pairs]
    return _fmt(V, edges)


def inputs():
    return _graph()


EXAMPLES = [
    "4 6\n0 1 1\n0 2 5\n1 2 2\n1 3 4\n2 3 1\n3 2 7\n",
    "4 6\n0 1 1\n0 2 -5\n1 2 2\n1 3 4\n2 3 1\n3 2 7\n",
    "4 6\n0 1 1\n0 2 5\n1 2 2\n1 3 4\n2 3 1\n3 2 -7\n",
    "1 0\n",
    "2 0\n",
    "2 2\n0 1 -1\n1 0 0\n",
    "2 2\n0 1 5\n1 0 -5\n",
    "3 3\n0 1 20000000\n1 2 20000000\n0 2 -20000000\n",
    _fmt(60, [(i, i + 1, -20000000) for i in range(59)]),
    _fmt(10, [(s, t, (s * 7 + t * 3) % 11) for s in range(10) for t in range(10) if s != t]),
]
