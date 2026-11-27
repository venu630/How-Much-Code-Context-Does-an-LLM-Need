import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """5 5
%#... ...#%
.#.#. .#.#.
.#.#. .#.#.
.#.#. .#.#.
...#L R#...
3 2
.L. .R#
%.. .%.
4 1
L.%. %..R
0 0
"""

EXAMPLES = [
    SAMPLE,
    "2 1\nL% %R\n0 0\n",
    "1 2\nL R\n% %\n0 0\n",
    "2 1\n%L R%\n0 0\n",
    "3 1\nL#% %#R\n0 0\n",
    "50 2\n" + "L" + "." * 48 + "% " + "%" + "." * 48 + "R\n"
    + "." * 50 + " " + "." * 50 + "\n0 0\n",
    "1 50\n" + "L R\n" + ". .\n" * 48 + "% %\n0 0\n",
    "4 3\nL... ...R\n.##. .##.\n...% %...\n2 2\nL# #R\n#% %#\n0 0\n",
    "12 12\n" + "".join(
        ("L" + "." * 11 if i == 0 else ("." * 11 + "%" if i == 11 else "." * 12))
        + " "
        + ("." * 11 + "R" if i == 0 else ("%" + "." * 11 if i == 11 else "." * 12))
        + "\n"
        for i in range(12)
    ) + "0 0\n",
]


@st.composite
def _room(draw, w, h, start_char, wall_p):
    n = w * h
    cells = []
    for _ in range(n):
        x = draw(st.integers(0, 99))
        cells.append("#" if x < wall_p else ".")
    s = draw(st.integers(0, n - 1))
    g = draw(st.integers(0, n - 2))
    if g >= s:
        g += 1
    cells[s] = start_char
    cells[g] = "%"
    return ["".join(cells[i * w:(i + 1) * w]) for i in range(h)]


@st.composite
def _dataset(draw):
    shape = draw(st.sampled_from(["tiny", "small", "line", "medium"]))
    if shape == "tiny":
        w = draw(st.integers(1, 3))
        h = draw(st.integers(1, 3))
    elif shape == "small":
        w = draw(st.integers(1, 8))
        h = draw(st.integers(1, 8))
    elif shape == "line":
        if draw(st.booleans()):
            w = draw(st.integers(1, 50))
            h = draw(st.integers(1, 2))
        else:
            w = draw(st.integers(1, 2))
            h = draw(st.integers(1, 50))
    else:
        w = draw(st.integers(5, 15))
        h = draw(st.integers(5, 15))
    if w * h < 2:
        if draw(st.booleans()):
            w = 2
        else:
            h = 2
    wall_p = draw(st.sampled_from([0, 10, 25, 40]))
    left = draw(_room(w, h, "L", wall_p))
    right = draw(_room(w, h, "R", wall_p))
    lines = ["%d %d" % (w, h)]
    for a, b in zip(left, right):
        lines.append(a + " " + b)
    return "\n".join(lines) + "\n"


def inputs():
    @st.composite
    def _all(draw):
        k = draw(st.integers(1, 3))
        parts = [draw(_dataset()) for _ in range(k)]
        return "".join(parts) + "0 0\n"
    return _all()
