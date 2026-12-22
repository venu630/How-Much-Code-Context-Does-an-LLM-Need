import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(grid):
    n = len(grid)
    m = len(grid[0])
    return f"{n} {m}\n" + "\n".join(grid) + "\n"


EXAMPLES = [
    "3 3\n#..\n..#\n...\n",
    "1 1\n.\n",
    "1 2\n..\n",
    "1 1\n#\n",
    "2 3\n###\n###\n",
    _fmt(["." * 20 for _ in range(20)]),
    _fmt(["".join("#" if (i + j) % 2 else "." for j in range(10)) for i in range(10)]),
    _fmt(["." * 15 if i % 2 == 0 else ("#" * 14 + "." if i % 4 == 1 else "." + "#" * 14)
          for i in range(15)]),
    "1 20\n....................\n",
    "20 1\n" + ".\n" * 20,
    _fmt(["..#..#....", ".#..#..#..", "....##....", "#.#....#.#", ".........."]),
]


@st.composite
def _grid(draw):
    n = draw(st.integers(1, 20))
    m = draw(st.integers(1, 20))
    mode = draw(st.sampled_from(["dense", "sparse", "mixed", "random", "pattern"]))
    if mode == "pattern":
        kind = draw(st.sampled_from(["checker", "stripes", "snake"]))
        rows = []
        for i in range(n):
            row = []
            for j in range(m):
                if kind == "checker":
                    c = "#" if (i + j) % 2 == 1 and draw(st.booleans()) else "."
                elif kind == "stripes":
                    c = "#" if j % 3 == 2 else "."
                else:
                    if i % 2 == 0:
                        c = "."
                    elif i % 4 == 1:
                        c = "." if j == m - 1 else "#"
                    else:
                        c = "." if j == 0 else "#"
                row.append(c)
            rows.append("".join(row))
    else:
        p = {"dense": 5, "sparse": 50, "mixed": 25, "random": draw(st.integers(0, 100))}[mode]
        cells = draw(st.lists(st.integers(0, 99), min_size=n * m, max_size=n * m))
        rows = ["".join("#" if cells[i * m + j] < p else "." for j in range(m)) for i in range(n)]
    return _fmt(rows)


def inputs():
    return _grid()
