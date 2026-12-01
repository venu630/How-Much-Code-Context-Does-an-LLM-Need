import hypothesis.strategies as st


def _fmt(grid):
    H = len(grid)
    W = len(grid[0])
    K = sum(r.count('#') for r in grid)
    return "%d %d %d\n" % (H, W, K) + "\n".join(grid) + "\n"


def _single(H, W, r, c):
    g = []
    for i in range(H):
        row = ['.'] * W
        if i == r:
            row[c] = '#'
        g.append(''.join(row))
    return _fmt(g)


EXAMPLES = [
    "3 3 5\n#.#\n.#.\n#.#\n",
    "3 7 7\n#...#.#\n..#...#\n.#..#..\n",
    "1 1 1\n#\n",
    _single(30, 40, 15, 20),
    _fmt(['#' * 40 for _ in range(40)]),
    _fmt(['.' * 10, '#.#.#.#.#.', '.' * 10, '.' * 10, '...#......', '.' * 10]),
    _fmt(['#' + '.' * 99]),
    _fmt(['.'] * 50 + ['#'] + ['.'] * 49),
    _single(20, 20, 19, 19),
    _fmt(['..#..', '.....', '#...#', '.....']),
]


@st.composite
def _grid(draw):
    H = draw(st.integers(1, 40))
    W = draw(st.integers(1, 40))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        p = draw(st.sampled_from([0.02, 0.05, 0.1]))
    elif mode == 1:
        p = draw(st.sampled_from([0.3, 0.5]))
    elif mode == 2:
        p = draw(st.sampled_from([0.8, 0.95, 1.0]))
    else:
        p = None
    if p is None:
        # explicit list of few strawberry positions
        n = draw(st.integers(1, min(H * W, 6)))
        cells = draw(st.lists(st.tuples(st.integers(0, H - 1), st.integers(0, W - 1)),
                              min_size=1, max_size=n, unique=True))
        g = [['.'] * W for _ in range(H)]
        for r, c in cells:
            g[r][c] = '#'
    else:
        thresh = int(p * 1000)
        vals = draw(st.lists(st.integers(0, 999), min_size=H * W, max_size=H * W))
        g = [['#' if vals[i * W + j] < thresh else '.' for j in range(W)] for i in range(H)]
        if not any('#' in row for row in g):
            r = draw(st.integers(0, H - 1))
            c = draw(st.integers(0, W - 1))
            g[r][c] = '#'
    return _fmt([''.join(row) for row in g])


def inputs():
    return _grid()
