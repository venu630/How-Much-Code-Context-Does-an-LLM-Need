import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(grid):
    h = len(grid)
    w = len(grid[0])
    return "%d %d\n" % (h, w) + "\n".join(grid) + "\n"


def _serpentine(h, w):
    rows = []
    for i in range(h):
        if i % 2 == 0:
            rows.append("." * w)
        else:
            if (i // 2) % 2 == 0:
                rows.append("#" * (w - 1) + ".")
            else:
                rows.append("." + "#" * (w - 1))
    return rows


EXAMPLES = [
    "3 3\n...\n...\n...\n",
    "3 5\n...#.\n.#.#.\n.#...\n",
    "1 2\n..\n",
    "2 1\n.\n.\n",
    _fmt(["." * 20 for _ in range(20)]),
    _fmt(_serpentine(20, 20)),
    "1 20\n" + "." * 20 + "\n",
    "20 1\n" + ".\n" * 20,
    "2 2\n.#\n..\n",
    _fmt(_serpentine(19, 7)),
]


def _largest_component(h, w, cells):
    seen = [[False] * w for _ in range(h)]
    best = []
    for i in range(h):
        for j in range(w):
            if cells[i][j] and not seen[i][j]:
                comp = []
                stack = [(i, j)]
                seen[i][j] = True
                while stack:
                    a, b = stack.pop()
                    comp.append((a, b))
                    for da, db in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                        na, nb = a + da, b + db
                        if 0 <= na < h and 0 <= nb < w and cells[na][nb] and not seen[na][nb]:
                            seen[na][nb] = True
                            stack.append((na, nb))
                if len(comp) > len(best):
                    best = comp
    return best


@st.composite
def _grid(draw):
    h = draw(st.integers(1, 20))
    if h == 1:
        w = draw(st.integers(2, 20))
    else:
        w = draw(st.integers(1, 20))
    density = draw(st.sampled_from([0, 5, 15, 25, 35, 45, 60]))
    vals = draw(st.lists(st.integers(0, 99), min_size=h * w, max_size=h * w))
    cells = [[vals[i * w + j] >= density for j in range(w)] for i in range(h)]
    comp = _largest_component(h, w, cells)
    if len(comp) < 2:
        comp = [(0, 0), (0, 1)] if w >= 2 else [(0, 0), (1, 0)]
    keep = set(comp)
    grid = []
    for i in range(h):
        grid.append("".join("." if (i, j) in keep else "#" for j in range(w)))
    return _fmt(grid)


def inputs():
    return _grid()
