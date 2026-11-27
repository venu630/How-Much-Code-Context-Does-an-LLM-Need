import hypothesis.strategies as st

EXAMPLES = [
    "0 1 2 3 4 5 6 7\n1 0 2 3 4 5 6 7\n7 6 5 4 3 2 1 0\n\n",
    "0 1 2 3 4 5 6 7\n\n",
    "1 0 2 3 4 5 6 7\n\n",
    "4 1 2 3 0 5 6 7\n\n",
    "0 7 3 4 2 5 1 6\n2 7 3 4 0 5 1 6\n7 0 3 4 2 5 1 6\n\n",
    "1 2 3 7 0 4 5 6\n1 2 3 0 4 5 6 7\n\n",
    "7 6 5 4 3 2 1 0\n\n",
    ("7 6 5 4 3 2 1 0\n0 7 3 4 2 5 1 6\n1 2 3 7 0 4 5 6\n" * 30) + "\n",
]


def _inv_parity(p):
    c = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                c += 1
    return c % 2


def _fix(p):
    p = list(p)
    z = p.index(0)
    dist = (z % 4) + (z // 4)
    if _inv_parity(p) != dist % 2:
        a = p.index(1)
        b = p.index(2)
        p[a], p[b] = p[b], p[a]
    return p


@st.composite
def _puzzles(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    lines = []
    for _ in range(n):
        p = draw(st.permutations(list(range(8))))
        p = _fix(p)
        lines.append(" ".join(map(str, p)))
    return "\n".join(lines) + "\n\n"


def inputs():
    return _puzzles()
