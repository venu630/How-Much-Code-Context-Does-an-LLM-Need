import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """4 4
   2
  2 3
 1 0 4
1 1 4 0
4 5
   2
  2 3
 3 0 4
1 1 4 0
4 1
   2
  2 3
 3 0 4
1 1 4 0
4 1
   1
  1 1
 1 1 1
1 1 1 0
4 2
   1
  1 1
 1 1 1
1 1 1 0
4 1
   0
  2 2
 5 0 7
0 5 7 0
4 2
   0
  0 3
 1 0 4
0 1 0 4
4 3
   0
  3 3
 3 2 3
0 3 0 3
4 2
   0
  3 3
 3 2 3
0 3 0 3
6 1
     1
    1 2
   1 1 0
  6 7 6 8
 0 7 6 8 2
6 6 7 2 2 0
5 9
    0
   0 0
  0 0 0
 0 0 0 0
0 0 0 0 0
5 3
    3
   3 2
  4 3 2
 4 4 0 3
3 3 3 0 3
0 0
"""


def board_text(n, c, rows, indent=False):
    lines = ["%d %d" % (n, c)]
    for i, r in enumerate(rows):
        pre = " " * (n - 1 - i) if indent else ""
        lines.append(pre + " ".join(map(str, r)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    # small: group of C adjacent to two empties
    "3 1\n1\n1 0\n0 2 2\n0 0\n",
    # C group with exactly one liberty
    "3 2\n2\n2 2\n1 0 1\n0 0\n",
    # big board all of player C except one empty
    board_text(10, 5, [[5] * (i + 1) for i in range(9)] + [[5] * 9 + [0]]) + "0 0\n",
    # big board alternating with many empties
    board_text(10, 3, [[(3 if (i + j) % 3 == 0 else (0 if (i + j) % 3 == 1 else 7)) for j in range(i + 1)] for i in range(10)]) + "0 0\n",
    # board with no C stones
    "3 9\n1\n1 0\n2 2 0\n0 0\n",
    # mixed multiple datasets
    "3 1\n0\n1 1\n0 1 0\n3 1\n1\n2 0\n1 1 2\n0 0\n",
    # all empty but one stone of C
    "4 4\n0\n0 0\n0 4 0\n0 0 0 0\n0 0\n",
]


@st.composite
def dataset(draw):
    n = draw(st.integers(min_value=3, max_value=10))
    c = draw(st.integers(min_value=1, max_value=9))
    others = draw(st.lists(st.integers(min_value=1, max_value=9), min_size=0, max_size=4))
    include_c = draw(st.integers(0, 9)) < 8
    palette = list(others)
    if include_c:
        palette += [c] * draw(st.integers(1, 4))
    zeros = draw(st.integers(1, 4))
    palette += [0] * zeros
    if not palette:
        palette = [0]
    total = n * (n + 1) // 2
    cells = draw(st.lists(st.sampled_from(palette), min_size=total, max_size=total))
    if 0 not in cells:
        k = draw(st.integers(0, total - 1))
        cells[k] = 0
    rows = []
    idx = 0
    for i in range(n):
        rows.append(cells[idx: idx + i + 1])
        idx += i + 1
    indent = draw(st.booleans())
    return board_text(n, c, rows, indent)


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=4))
    return "".join(ds) + "0 0\n"


def inputs():
    return _inputs()
