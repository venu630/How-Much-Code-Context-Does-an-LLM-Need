# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, s, t, edges):
    lines = [f"{n} {len(edges)} {s} {t}"]
    for u, v, a, b in edges:
        lines.append(f"{u} {v} {a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 3 2 3\n1 4 1 100\n1 2 1 10\n1 3 20 1\n",
    "8 12 3 8\n2 8 685087149 857180777\n6 7 298270585 209942236\n2 4 346080035 234079976\n2 5 131857300 22507157\n4 8 30723332 173476334\n2 6 480845267 448565596\n1 4 181424400 548830121\n4 5 57429995 195056405\n7 8 160277628 479932440\n1 6 475692952 203530153\n3 5 336869679 160714712\n2 7 389775999 199123879\n",
    "2 1 1 2\n1 2 1 1\n",
    "2 1 2 1\n1 2 1000000000 1000000000\n",
    _fmt(6, 1, 6, [(i, i + 1, 1000000000, 1000000000) for i in range(1, 6)]),
    _fmt(7, 7, 1, [(1, i, i, 8 - i) for i in range(2, 8)]),
    _fmt(5, 3, 4, [(u, v, 1, 1) for u in range(1, 6) for v in range(u + 1, 6)]),
    _fmt(40, 1, 40, [(i, i + 1, 1000000000, 1) for i in range(1, 40)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    s = draw(st.integers(min_value=1, max_value=n))
    t = draw(st.integers(min_value=1, max_value=n).filter(lambda x: x != s))
    perm = draw(st.permutations(list(range(1, n + 1))))
    small = draw(st.booleans())
    wmax = 20 if small else 10**9
    w = st.integers(min_value=1, max_value=wmax)
    pairs = set()
    for i in range(1, n):
        j = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[j]
        pairs.add((min(a, b), max(a, b)))
    max_total = min(n * (n - 1) // 2, 200)
    extra = draw(st.integers(min_value=0, max_value=max_total - len(pairs)))
    for _ in range(extra):
        u = draw(st.integers(min_value=1, max_value=n))
        v = draw(st.integers(min_value=1, max_value=n))
        if u == v:
            continue
        pairs.add((min(u, v), max(u, v)))
    pairs = sorted(pairs)
    pairs = draw(st.permutations(pairs))
    edges = []
    for u, v in pairs:
        edges.append((u, v, draw(w), draw(w)))
    return _fmt(n, s, t, edges)


def inputs():
    return _graph()
