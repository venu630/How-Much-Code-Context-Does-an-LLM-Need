import hypothesis.strategies as st


def _fmt(n, m, vals):
    lines = [f"{n} {m}"]
    for i in range(n):
        lines.append(" ".join(map(str, vals[i * m:(i + 1) * m])))
    return "\n".join(lines) + "\n"


def _balanced_det(n, k):
    # M = k*n, row r contains k elements of each group (deterministic, shuffled-ish)
    m = k * n
    rows = [[] for _ in range(n)]
    for g in range(n):
        elems = [g * m + c + 1 for c in range(m)]
        for r in range(n):
            chunk = elems[r * k:(r + 1) * k]
            rows[(r + g) % n].extend(chunk)
    vals = []
    for idx, row in enumerate(rows):
        if idx % 2:
            row = row[::-1]
        vals.extend(row)
    return _fmt(n, m, vals)


EXAMPLES = [
    "3 2\n2 6\n4 3\n1 5\n",
    "3 4\n1 4 7 10\n2 5 8 11\n3 6 9 12\n",
    "1 1\n1\n",
    _fmt(1, 10, list(range(10, 0, -1))),
    _fmt(10, 1, list(range(10, 0, -1))),
    _fmt(10, 20, list(range(200, 0, -1))),
    _balanced_det(14, 1),
    _balanced_det(5, 2),
    _fmt(5, 5, [r * 5 + c + 1 for r in range(5) for c in range(5)]),
]


@st.composite
def _line_case(draw):
    if draw(st.booleans()):
        n, m = 1, draw(st.integers(min_value=1, max_value=200))
    else:
        n, m = draw(st.integers(min_value=1, max_value=200)), 1
    perm = draw(st.permutations(list(range(1, n * m + 1))))
    return _fmt(n, m, list(perm))


@st.composite
def _block_case(draw):
    n = draw(st.integers(min_value=1, max_value=20))
    m = draw(st.integers(min_value=1, max_value=max(1, min(20, 200 // n))))
    order = draw(st.permutations(list(range(n))))
    vals = []
    for g in order:
        row = draw(st.permutations([g * m + c + 1 for c in range(m)]))
        vals.extend(row)
    return _fmt(n, m, vals)


@st.composite
def _balanced_case(draw):
    n = draw(st.integers(min_value=1, max_value=14))
    kmax = max(1, 200 // (n * n))
    k = draw(st.integers(min_value=1, max_value=kmax))
    m = k * n
    rows = [[] for _ in range(n)]
    for g in range(n):
        elems = draw(st.permutations([g * m + c + 1 for c in range(m)]))
        rorder = draw(st.permutations(list(range(n))))
        for r in range(n):
            rows[rorder[r]].extend(elems[r * k:(r + 1) * k])
    vals = []
    for row in rows:
        vals.extend(draw(st.permutations(row)))
    return _fmt(n, m, vals)


def inputs():
    return st.one_of(_line_case(), _block_case(), _balanced_case(), _balanced_case())
