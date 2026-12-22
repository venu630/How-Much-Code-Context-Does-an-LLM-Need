# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n1 1\n",
    "1\n-1 -1\n",
    "2\n1 1 1 1\n1 1 1 1\n",
    "2\n-1 -1 -1 -1\n-1 -1 -1 -1\n",
    "2\n1 1 -1 -1\n2 2 2 2\n",
    "3\n-1 -1 -1 -1 -1 -1\n-1 -1 2 2 -1 -1\n-1 -1 -1 -1 -1 -1\n",
    "3\n1 1 1 1 1 1\n2 1 2 1 2 1\n3 1 3 1 3 1\n",
    "3\n3 3 1 2 -1 -1\n2 2 3 1 1 1\n-1 -1 2 3 3 3\n",
]


def _fmt(n, grid):
    lines = [str(n)]
    for row in grid:
        lines.append(" ".join(f"{r} {c}" for (r, c) in row))
    return "\n".join(lines) + "\n"


@st.composite
def _grid(draw):
    n = draw(st.integers(min_value=1, max_value=25))
    mode = draw(st.integers(min_value=0, max_value=4))
    grid = []
    if mode == 0:
        grid = [[(-1, -1)] * n for _ in range(n)]
    elif mode == 1:
        tr = draw(st.integers(min_value=1, max_value=n))
        tc = draw(st.integers(min_value=1, max_value=n))
        grid = [[(tr, tc)] * n for _ in range(n)]
    elif mode == 2:
        grid = [[(i + 1, 1)] * n for i in range(n)]
    elif mode == 3:
        cell = st.one_of(
            st.just((-1, -1)),
            st.tuples(st.integers(1, n), st.integers(1, n)),
        )
        grid = [[draw(cell) for _ in range(n)] for _ in range(n)]
    else:
        for i in range(n):
            row = []
            for j in range(n):
                k = draw(st.integers(min_value=0, max_value=3))
                if k == 0:
                    row.append((-1, -1))
                elif k == 1:
                    row.append((i + 1, j + 1))
                else:
                    row.append((draw(st.integers(1, n)), draw(st.integers(1, n))))
            grid.append(row)
    return _fmt(n, grid)


def inputs():
    return _grid()
