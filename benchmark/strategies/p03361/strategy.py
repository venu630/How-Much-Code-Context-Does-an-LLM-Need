import hypothesis.strategies as st


def _fmt(grid):
    h = len(grid)
    w = len(grid[0])
    return "%d %d\n" % (h, w) + "".join("".join(r) + "\n" for r in grid)


EXAMPLES = [
    "3 3\n.#.\n###\n.#.\n",
    "5 5\n#.#.#\n.#.#.\n#.#.#\n.#.#.\n#.#.#\n",
    "11 11\n...#####...\n.##.....##.\n#..##.##..#\n#..##.##..#\n#.........#\n#...###...#\n.#########.\n.#.#.#.#.#.\n##.#.#.#.##\n..##.#.##..\n.##..#..##.\n",
    "1 1\n#\n",
    "1 1\n.\n",
    "1 2\n##\n",
    "2 1\n#\n.\n",
    _fmt([["#"] * 50 for _ in range(50)]),
    _fmt([["."] * 50 for _ in range(50)]),
    _fmt([["#" if j < 49 else "." for j in range(50)] for _ in range(49)] + [["."] * 49 + ["#"]]),
]


@st.composite
def _grid(draw):
    h = draw(st.one_of(st.integers(1, 5), st.integers(1, 50)))
    w = draw(st.one_of(st.integers(1, 5), st.integers(1, 50)))
    mode = draw(st.sampled_from(["random", "dense", "sparse", "all", "none",
                                 "checker", "domino", "domino_plus_one"]))
    if mode in ("random", "dense", "sparse"):
        p = {"random": 50, "dense": 85, "sparse": 15}[mode]
        cells = draw(st.lists(st.integers(0, 99), min_size=h * w, max_size=h * w))
        grid = [["#" if cells[i * w + j] < p else "." for j in range(w)] for i in range(h)]
    elif mode == "all":
        grid = [["#"] * w for _ in range(h)]
    elif mode == "none":
        grid = [["."] * w for _ in range(h)]
    elif mode == "checker":
        par = draw(st.integers(0, 1))
        grid = [["#" if (i + j) % 2 == par else "." for j in range(w)] for i in range(h)]
    else:
        grid = [["."] * w for _ in range(h)]
        k = draw(st.integers(0, max(1, h * w // 2)))
        for _ in range(k):
            i = draw(st.integers(0, h - 1))
            j = draw(st.integers(0, w - 1))
            dirs = []
            if i + 1 < h:
                dirs.append((1, 0))
            if j + 1 < w:
                dirs.append((0, 1))
            if not dirs:
                continue
            dy, dx = draw(st.sampled_from(dirs))
            grid[i][j] = "#"
            grid[i + dy][j + dx] = "#"
        if mode == "domino_plus_one":
            i = draw(st.integers(0, h - 1))
            j = draw(st.integers(0, w - 1))
            grid[i][j] = "#"
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                y, x = i + dy, j + dx
                if 0 <= y < h and 0 <= x < w:
                    grid[y][x] = "."
    return _fmt(grid)


def inputs():
    return _grid()
