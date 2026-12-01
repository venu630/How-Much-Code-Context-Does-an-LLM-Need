import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 5\n##...\n.##..\n..##.\n...##\n",
    "5 3\n###\n..#\n###\n#..\n###\n",
    "4 5\n##...\n.###.\n.###.\n...##\n",
    "2 2\n##\n.#\n",
    "2 2\n#.\n##\n",
    "2 2\n##\n##\n",
    "8 8\n" + "########\n" * 8,
    "8 8\n" + "".join("." * i + "##" + "." * (6 - i) + "\n" for i in range(7)) + ".......#\n",
    "2 8\n########\n.......#\n",
    "8 2\n#.\n#.\n#.\n#.\n#.\n##\n.#\n.#\n",
    "3 3\n#..\n###\n..#\n",
]


@st.composite
def _grid(draw):
    h = draw(st.integers(2, 8))
    w = draw(st.integers(2, 8))
    moves = ["D"] * (h - 1) + ["R"] * (w - 1)
    perm = draw(st.permutations(moves))
    cells = set()
    r, c = 0, 0
    cells.add((r, c))
    for m in perm:
        if m == "D":
            r += 1
        else:
            c += 1
        cells.add((r, c))
    # half the time keep pure path
    mode = draw(st.integers(0, 3))
    if mode >= 2:
        extra = 0
    else:
        extra = draw(st.integers(0, h * w - len(cells)))
    for _ in range(extra):
        frontier = set()
        for (y, x) in cells:
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and (ny, nx) not in cells:
                    frontier.add((ny, nx))
        if not frontier:
            break
        fl = sorted(frontier)
        idx = draw(st.integers(0, len(fl) - 1))
        cells.add(fl[idx])
    lines = [f"{h} {w}"]
    for y in range(h):
        lines.append("".join("#" if (y, x) in cells else "." for x in range(w)))
    return "\n".join(lines) + "\n"


def inputs():
    return _grid()
