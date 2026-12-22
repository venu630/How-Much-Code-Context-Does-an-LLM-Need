# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(grid):
    h = len(grid)
    w = len(grid[0])
    return f"{h} {w}\n" + "\n".join(grid) + "\n"


EXAMPLES = [
    "4 4\n##.#\n....\n##.#\n.#.#\n",
    "3 3\n#..\n.#.\n..#\n",
    "4 5\n.....\n.....\n..#..\n.....\n",
    "7 6\n......\n....#.\n.#....\n..#...\n..#...\n......\n.#..#.\n",
    "1 1\n#\n",
    "1 5\n..#..\n",
    "5 1\n.\n.\n#\n.\n#\n",
    _fmt(["#" * 100 for _ in range(100)]),
    _fmt(["." * 100 for _ in range(99)] + ["." * 99 + "#"]),
]


@st.composite
def _grid(draw):
    h = draw(st.integers(1, 100))
    w = draw(st.integers(1, 100))
    mode = draw(st.sampled_from(["sparse", "dense", "mixed", "rows"]))
    if mode == "sparse":
        p = draw(st.sampled_from([0.02, 0.05, 0.1]))
    elif mode == "dense":
        p = draw(st.sampled_from([0.6, 0.9, 1.0]))
    else:
        p = draw(st.sampled_from([0.2, 0.3, 0.5]))
    # Use a deterministic pattern seeded by drawn integers to keep draws cheap
    seed = draw(st.integers(0, 2**31 - 1))
    thr = int(p * 1000)
    grid = []
    x = seed
    empty_rows = set()
    empty_cols = set()
    if mode == "rows":
        empty_rows = set(draw(st.lists(st.integers(0, h - 1), max_size=h)))
        empty_cols = set(draw(st.lists(st.integers(0, w - 1), max_size=w)))
    for i in range(h):
        row = []
        for j in range(w):
            x = (x * 1103515245 + 12345) % (2**31)
            c = "#" if (x >> 8) % 1000 < thr else "."
            if i in empty_rows or j in empty_cols:
                c = "."
            row.append(c)
        grid.append(row)
    if not any("#" in r for r in grid):
        i = draw(st.integers(0, h - 1))
        j = draw(st.integers(0, w - 1))
        grid[i][j] = "#"
    return _fmt(["".join(r) for r in grid])


def inputs():
    return _grid()
