import itertools
from hypothesis import strategies as st


def _fmt(n, rows):
    lines = [str(n)]
    for r in rows:
        lines.append(" ".join(map(str, r)))
    return "\n".join(lines) + "\n"


def _rows_from_order(n, order):
    rows = [[] for _ in range(n)]
    for a, b in order:
        rows[a - 1].append(b)
        rows[b - 1].append(a)
    return rows


def _circle(n):
    # round-robin circle method, n even
    players = list(range(1, n + 1))
    order = []
    for _ in range(n - 1):
        for k in range(n // 2):
            order.append((players[k], players[n - 1 - k]))
        players = [players[0]] + [players[-1]] + players[1:-1]
    return _rows_from_order(n, order)


def _lex(n):
    return [[j for j in range(1, n + 1) if j != i] for i in range(1, n + 1)]


def _rev(n):
    return [[j for j in range(n, 0, -1) if j != i] for i in range(1, n + 1)]


EXAMPLES = [
    "3\n2 3\n1 3\n1 2\n",
    "4\n2 3 4\n1 3 4\n4 1 2\n3 1 2\n",
    "3\n2 3\n3 1\n1 2\n",
    _fmt(20, _circle(20)),
    _fmt(20, _lex(20)),
    _fmt(25, _lex(25)),
    _fmt(18, _rev(18)),
    _fmt(5, [[2, 3, 4, 5], [3, 1, 4, 5], [1, 2, 4, 5], [1, 2, 3, 5], [1, 2, 3, 4]]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=22))
    mode = draw(st.sampled_from(["feasible", "feasible", "random", "perturb"]))
    pairs = list(itertools.combinations(range(1, n + 1), 2))
    if mode == "random":
        rows = []
        for i in range(1, n + 1):
            others = [j for j in range(1, n + 1) if j != i]
            rows.append(list(draw(st.permutations(others))))
        return _fmt(n, rows)
    order = draw(st.permutations(pairs))
    rows = _rows_from_order(n, order)
    if mode == "perturb":
        k = draw(st.integers(min_value=1, max_value=3))
        for _ in range(k):
            i = draw(st.integers(min_value=0, max_value=n - 1))
            if draw(st.booleans()):
                a = draw(st.integers(min_value=0, max_value=n - 2))
                b = draw(st.integers(min_value=0, max_value=n - 2))
                rows[i][a], rows[i][b] = rows[i][b], rows[i][a]
            else:
                rows[i] = list(draw(st.permutations(rows[i])))
    return _fmt(n, rows)


def inputs():
    return _gen()
