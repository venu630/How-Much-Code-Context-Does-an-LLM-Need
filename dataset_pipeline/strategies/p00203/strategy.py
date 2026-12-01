# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(datasets):
    out = []
    for grid in datasets:
        Y = len(grid)
        X = len(grid[0])
        out.append(f"{X} {Y}")
        for row in grid:
            out.append(" ".join(map(str, row)))
    out.append("0 0")
    return "\n".join(out) + "\n"


SAMPLE = """5 5
0 0 0 0 1
2 1 0 2 0
1 0 0 1 1
0 2 1 2 0
0 1 0 0 0
5 5
0 0 1 0 0
2 1 0 2 0
1 0 0 1 1
0 2 1 2 0
0 1 0 0 0
15 15
""" + "\n".join(" ".join(["0"] * 15) for _ in range(15)) + "\n0 0\n"

EXAMPLES = [
    SAMPLE,
    "1 1\n0\n0 0\n",
    "1 1\n1\n0 0\n",
    "1 3\n0\n2\n0\n0 0\n",
    "3 2\n0 0 0\n2 2 2\n0 0\n",
    "2 4\n0 0\n2 0\n1 2\n0 0\n0 0\n",
    _fmt([[[2 if (r > 0 and (r + c) % 3 == 0) else 0 for c in range(15)] for r in range(15)]]),
    _fmt([[[1] * 15 for _ in range(15)], [[0] * 15 for _ in range(15)]]),
    "15 1\n0 1 0 1 0 1 0 1 0 1 0 1 0 1 0\n0 0\n",
]


@st.composite
def _grid(draw):
    X = draw(st.integers(1, 15))
    Y = draw(st.integers(1, 15))
    weights = draw(st.sampled_from([
        [0, 0, 0, 1, 2],
        [0, 1, 2],
        [0, 0, 2, 2, 1],
        [0, 0, 0, 0, 1],
        [0, 2],
        [1, 1, 0, 2],
    ]))
    grid = []
    for r in range(Y):
        row = []
        for c in range(X):
            v = draw(st.sampled_from(weights))
            if r == 0 and v == 2:
                v = 0
            row.append(v)
        grid.append(row)
    return grid


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 5))
    datasets = [draw(_grid()) for _ in range(n)]
    return _fmt(datasets)


def inputs():
    return _inputs()
