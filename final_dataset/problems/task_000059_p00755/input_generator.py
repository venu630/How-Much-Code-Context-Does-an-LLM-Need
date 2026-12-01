import hypothesis.strategies as st

SAMPLE = """3 5 5
1 6 3 2 5
2 5 4 6 1
1 2 4 1 5
4 5 6
1 5 6 1 2
1 4 6 3 2
1 5 2 3 2
1 1 2 3 2
1 1 5
1
1 8 6
1 2 3 4 5 1 2 3
8 1 1
1
2
3
4
5
1
2
3
8 8 6
5 2 5 2 6 5 4 2
4 2 2 2 5 2 2 2
4 4 4 2 5 2 2 2
6 4 5 2 2 2 6 6
6 6 5 5 2 2 6 6
6 2 5 4 2 2 6 6
2 4 4 4 6 2 2 6
2 2 2 5 5 2 2 2
8 8 2
3 3 5 4 1 6 2 3
2 3 6 4 3 6 2 2
4 1 6 6 6 4 4 4
2 5 3 6 3 6 3 5
3 1 3 4 1 5 6 3
1 6 6 3 5 1 5 3
2 4 2 2 2 6 5 3
4 1 3 6 1 5 5 4
0 0 0
"""


def _grid(h, w, c, rows):
    lines = ["%d %d %d" % (h, w, c)]
    for r in rows:
        lines.append(" ".join(map(str, r)))
    return lines


def _checker(h, w):
    return [[(i + j) % 6 + 1 for j in range(w)] for i in range(h)]


EXAMPLES = [
    SAMPLE,
    "1 1 1\n1\n0 0 0\n",
    "1 1 6\n3\n0 0 0\n",
    "\n".join(_grid(8, 8, 3, [[3] * 8 for _ in range(8)])) + "\n0 0 0\n",
    "\n".join(_grid(8, 8, 1, _checker(8, 8))) + "\n0 0 0\n",
    "\n".join(_grid(2, 3, 2, [[1, 2, 1], [2, 1, 2]])
              + _grid(8, 1, 4, [[(i % 6) + 1] for i in range(8)])) + "\n0 0 0\n",
    "\n".join(_grid(1, 8, 5, [[1, 2, 3, 4, 6, 1, 2, 3]])) + "\n0 0 0\n",
    "\n".join(_grid(8, 8, 2, [[((i * 3 + j * 5) % 6) + 1 for j in range(8)] for i in range(8)])) + "\n0 0 0\n",
]


@st.composite
def _dataset(draw):
    h = draw(st.integers(1, 8))
    w = draw(st.integers(1, 8))
    c = draw(st.integers(1, 6))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        pal = list(range(1, 7))
    else:
        k = draw(st.integers(1, 6))
        pal = draw(st.permutations(list(range(1, 7))))[:k]
    rows = [[draw(st.sampled_from(pal)) for _ in range(w)] for _ in range(h)]
    return _grid(h, w, c, rows)


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 3))
    lines = []
    for _ in range(n):
        lines.extend(draw(_dataset()))
    lines.append("0 0 0")
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
