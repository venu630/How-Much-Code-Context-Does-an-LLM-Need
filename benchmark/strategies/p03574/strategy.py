# MASK_UNREACHABLE
# Note: the reference program does `from fractions import gcd`, which was removed
# in Python 3.9. That import runs before any input is read, so no input can avoid
# the ImportError. The generator below produces valid inputs for the problem.
from hypothesis import strategies as st


def _fmt(grid):
    h = len(grid)
    w = len(grid[0])
    return "%d %d\n" % (h, w) + "\n".join(grid) + "\n"


EXAMPLES = [
    "3 5\n.....\n.#.#.\n.....\n",
    "3 5\n#####\n#####\n#####\n",
    "6 6\n#####.\n#.#.##\n####.#\n.#..#.\n#.##..\n#.#...\n",
    "1 1\n.\n",
    "1 1\n#\n",
    "3 3\n###\n#.#\n###\n",
    "1 5\n#.#.#\n",
    "5 1\n.\n#\n.\n#\n.\n",
    _fmt(["." * 50 for _ in range(50)]),
    _fmt([("#." * 25) if i % 2 == 0 else (".#" * 25) for i in range(50)]),
]


@st.composite
def _grid(draw):
    h = draw(st.integers(min_value=1, max_value=50))
    w = draw(st.integers(min_value=1, max_value=50))
    mode = draw(st.sampled_from(["random", "sparse", "dense", "all_dot", "all_bomb"]))
    if mode == "all_dot":
        rows = ["." * w for _ in range(h)]
    elif mode == "all_bomb":
        rows = ["#" * w for _ in range(h)]
    else:
        if mode == "sparse":
            weights = "......#"
        elif mode == "dense":
            weights = "#######."
        else:
            weights = ".#"
        rows = []
        for _ in range(h):
            row = draw(st.lists(st.sampled_from(list(weights)), min_size=w, max_size=w))
            rows.append("".join(row))
    return _fmt(rows)


def inputs():
    return _grid()
