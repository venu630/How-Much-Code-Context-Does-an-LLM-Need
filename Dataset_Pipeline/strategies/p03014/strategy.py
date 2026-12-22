import hypothesis.strategies as st


def _one(grid):
    h = len(grid)
    w = len(grid[0])
    return "%d %d\n" % (h, w) + "\n".join(grid) + "\n"


def _fmt(grid):
    # The reference program runs main() twice, so the test case is given twice.
    s = _one(grid)
    return s + s


SAMPLE1 = _fmt(["#..#..", ".....#", "....#.", "#.#..."])
SAMPLE2 = _fmt(["..#...#.", "....#...", "##......", "..###..#",
                "...#..#.", "##....#.", "#...#...", "###.#..#"])


EXAMPLES = [
    SAMPLE1,
    SAMPLE2,
    _fmt(["."]),
    _fmt(["..#.."]),
    _fmt([".", "#", ".", ".", "."]),
    _fmt(["###", "#.#", "###"]),
    _fmt(["." * 50 for _ in range(50)]),
    _fmt([("#." * 20) if i % 2 == 0 else (".#" * 20) for i in range(40)]),
    _fmt([".#", "#."]),
]


@st.composite
def _grid(draw):
    kind = draw(st.sampled_from(["small", "medium", "line_row", "line_col", "dense", "sparse"]))
    if kind == "small":
        h = draw(st.integers(1, 5))
        w = draw(st.integers(1, 5))
    elif kind == "line_row":
        h = 1
        w = draw(st.integers(1, 100))
    elif kind == "line_col":
        h = draw(st.integers(1, 100))
        w = 1
    else:
        h = draw(st.integers(1, 40))
        w = draw(st.integers(1, 40))

    if kind == "dense":
        p = draw(st.integers(60, 95))
    elif kind == "sparse":
        p = draw(st.integers(0, 15))
    else:
        p = draw(st.integers(0, 100))

    vals = draw(st.lists(st.integers(0, 99), min_size=h * w, max_size=h * w))
    cells = ["#" if v < p else "." for v in vals]
    if "." not in cells:
        idx = draw(st.integers(0, h * w - 1))
        cells[idx] = "."
    grid = ["".join(cells[i * w:(i + 1) * w]) for i in range(h)]
    return _fmt(grid)


def inputs():
    return _grid()
