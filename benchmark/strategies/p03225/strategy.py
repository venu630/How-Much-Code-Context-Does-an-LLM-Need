from hypothesis import strategies as st

SAMPLE1 = "5 4\n#.##\n.##.\n#...\n..##\n...#\n"
SAMPLE2 = """13 27
......#.........#.......#..
#############...#.....###..
..............#####...##...
...#######......#...#######
...#.....#.....###...#...#.
...#######....#.#.#.#.###.#
..............#.#.#...#.#..
#############.#.#.#...###..
#...........#...#...#######
#..#######..#...#...#.....#
#..#.....#..#...#...#.###.#
#..#######..#...#...#.#.#.#
#..........##...#...#.#####
"""


def _grid(h, w, f):
    return "%d %d\n" % (h, w) + "".join(
        "".join(f(i, j) for j in range(w)) + "\n" for i in range(h))


EXAMPLES = [
    SAMPLE1,
    SAMPLE2,
    "1 1\n#\n",
    "1 1\n.\n",
    _grid(2, 2, lambda i, j: "#"),
    _grid(3, 3, lambda i, j: "#"),
    _grid(30, 30, lambda i, j: "#"),
    _grid(20, 25, lambda i, j: "#" if (i + j) % 2 == 0 else "."),
    _grid(1, 300, lambda i, j: "#"),
    _grid(300, 1, lambda i, j: "#" if i % 3 != 1 else "."),
]


@st.composite
def _inputs(draw):
    h = draw(st.integers(1, 40))
    w = draw(st.integers(1, 40))
    density = draw(st.sampled_from([0, 10, 30, 50, 70, 90, 100, 100]))
    mode = draw(st.integers(0, 3))
    rows = []
    for i in range(h):
        row = []
        for j in range(w):
            if mode == 0:
                # random density
                if density == 0:
                    c = "."
                elif density == 100:
                    c = "#"
                else:
                    c = "#" if draw(st.integers(0, 99)) < density else "."
            elif mode == 1:
                # coins concentrated on some anti-diagonals
                c = "#" if (i + j) % 3 == 0 or draw(st.integers(0, 99)) < density // 4 else "."
            elif mode == 2:
                c = "#" if (i + j) % 2 == 0 else "."
            else:
                c = "#" if draw(st.booleans()) else "."
            row.append(c)
        rows.append("".join(row))
    return "%d %d\n" % (h, w) + "\n".join(rows) + "\n"


def inputs():
    return _inputs()
