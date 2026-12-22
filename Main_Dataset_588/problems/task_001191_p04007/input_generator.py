from hypothesis import strategies as st


def _grid(H, W, cells):
    rows = []
    for i in range(H):
        r = []
        for j in range(W):
            r.append('#' if (i, j) in cells else '.')
        rows.append(''.join(r))
    return "%d %d\n" % (H, W) + "\n".join(rows) + "\n"


EXAMPLES = [
    "5 5\n.....\n.#.#.\n.....\n.#.#.\n.....\n",
    "7 13\n.............\n.###.###.###.\n.#.#.#...#...\n.###.#...#...\n.#.#.#.#.#...\n.#.#.###.###.\n.............\n",
    "3 3\n...\n.#.\n...\n",
    "3 10\n..........\n.########.\n..........\n",
    "10 3\n...\n.#.\n.#.\n.#.\n.#.\n.#.\n.#.\n.#.\n.#.\n...\n",
    _grid(100, 150, {(i, j) for i in range(1, 99) for j in range(1, 149)}),
    _grid(60, 60, {(i, j) for i in range(1, 59) for j in range(1, 59) if (i + j) % 2 == 0}),
    _grid(4, 4, {(1, 1), (2, 2)}),
]


@st.composite
def _gen(draw):
    H = draw(st.integers(3, 60))
    W = draw(st.integers(3, 100))
    dens = draw(st.integers(1, 100))
    cells = set()
    for i in range(1, H - 1):
        for j in range(1, W - 1):
            if draw(st.integers(1, 100)) <= dens:
                cells.add((i, j))
    if not cells:
        i = draw(st.integers(1, H - 2))
        j = draw(st.integers(1, W - 2))
        cells.add((i, j))
    return _grid(H, W, cells)


def inputs():
    return _gen()
