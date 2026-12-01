import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\no..\n...\no.#\n",
    "9 10\n.#....o#..\n.#..#..##o\n.....#o.##\n.###.#o..o\n#.#...##.#\n..#..#.###\n#o.....#..\n....###..o\no.......o#\n",
    "1 1\no\n",
    "1 5\no.o..\n",
    "5 1\no\n#\no\n.\n.\n",
    "3 3\nooo\nooo\nooo\n",
    "10 10\n" + "".join("o" * 10 + "\n" for _ in range(10)),
    "50 50\n" + "o" + "." * 49 + "\n" + "".join("." * 50 + "\n" for _ in range(49)),
    "50 2\n" + "".join(("o." if i % 7 == 0 else ("#." if i % 5 == 0 else "..")) + "\n" for i in range(50)),
    "4 4\no#..\n#...\n..o#\n...o\n",
]


@st.composite
def _grid(draw):
    n = draw(st.integers(1, 20))
    m = draw(st.integers(1, 20))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alphabet = ".....##o"
    elif mode == 1:
        alphabet = "..o"
    elif mode == 2:
        alphabet = "...###o"
    else:
        alphabet = "........o"
    cells = draw(st.lists(st.sampled_from(alphabet), min_size=n * m, max_size=n * m))
    cnt = 0
    for k in range(n * m):
        if cells[k] == "o":
            cnt += 1
            if cnt > 100:
                cells[k] = "."
    if cnt == 0:
        pos = draw(st.integers(0, n * m - 1))
        cells[pos] = "o"
    lines = ["".join(cells[i * m:(i + 1) * m]) for i in range(n)]
    return "%d %d\n" % (n, m) + "\n".join(lines) + "\n"


def inputs():
    return _grid()
