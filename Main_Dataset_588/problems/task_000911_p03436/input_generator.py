import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n..#\n#..\n...\n",
    "2 2\n..\n..\n",
    "2 2\n.#\n#.\n",
    "2 2\n.#\n..\n",
    "2 3\n...\n...\n",
    "3 2\n..\n#.\n..\n",
    "4 5\n.#...\n.#.#.\n.#.#.\n...#.\n",
    "2 10\n..........\n#########.\n",
    "10 10\n" + "\n".join(["." * 10] * 10) + "\n",
    "12 13\n" + "\n".join(
        "".join("." if (i % 4 != 1 or j == (0 if i % 8 == 5 else 12)) else "#" for j in range(13))
        for i in range(12)) + "\n",
]


@st.composite
def _grid(draw):
    H = draw(st.integers(2, 15))
    maxw = max(2, min(15, 160 // H))
    W = draw(st.integers(2, maxw))
    mode = draw(st.sampled_from(["random", "path", "dense", "sparse", "blocked"]))
    if mode == "sparse":
        p = draw(st.sampled_from([0, 1, 2]))
    elif mode == "dense":
        p = draw(st.sampled_from([5, 6, 7, 8]))
    else:
        p = draw(st.integers(0, 10))
    cells = draw(st.lists(st.integers(0, 9), min_size=H * W, max_size=H * W))
    g = [["#" if cells[i * W + j] < p else "." for j in range(W)] for i in range(H)]
    if mode == "path":
        # carve a monotone path
        moves = draw(st.permutations(["D"] * (H - 1) + ["R"] * (W - 1)))
        i = j = 0
        g[0][0] = "."
        for m in moves:
            if m == "D":
                i += 1
            else:
                j += 1
            g[i][j] = "."
    if mode == "blocked":
        # wall around the goal
        if H >= 2:
            g[H - 2][W - 1] = "#"
        g[H - 1][W - 2] = "#"
    g[0][0] = "."
    g[H - 1][W - 1] = "."
    return "%d %d\n" % (H, W) + "\n".join("".join(r) for r in g) + "\n"


def inputs():
    return _grid()
