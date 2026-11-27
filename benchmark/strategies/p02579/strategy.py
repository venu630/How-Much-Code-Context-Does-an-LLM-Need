import hypothesis.strategies as st


def _fmt(h, w, c, d, rows):
    return f"{h} {w}\n{c[0]} {c[1]}\n{d[0]} {d[1]}\n" + "\n".join(rows) + "\n"


EXAMPLES = [
    "4 4\n1 1\n4 4\n..#.\n..#.\n.#..\n.#..\n",
    "4 4\n1 4\n4 1\n.##.\n####\n####\n.##.\n",
    "4 4\n2 2\n3 3\n....\n....\n....\n....\n",
    "4 5\n1 2\n2 5\n#.###\n####.\n#..##\n#..##\n",
    "1 2\n1 1\n1 2\n..\n",
    "2 1\n2 1\n1 1\n.\n.\n",
    _fmt(1, 200, (1, 1), (1, 200), [("." + "##" ) * 66 + ".#"[:2]]),
    _fmt(50, 50, (1, 1), (50, 50), ["." * 50 for _ in range(50)]),
    _fmt(5, 30, (3, 1), (3, 30), ["".join("#" if (j % 6 >= 3) else "." for j in range(30)) for _ in range(5)]),
    _fmt(1, 7, (1, 1), (1, 7), [".#####."]),
]


@st.composite
def _gen(draw):
    h = draw(st.integers(1, 60))
    w = draw(st.integers(1 if h >= 2 else 2, 60))
    density = draw(st.integers(0, 10))
    cells = draw(st.lists(st.integers(0, 9), min_size=h * w, max_size=h * w))
    grid = [["#" if cells[i * w + j] < density else "." for j in range(w)] for i in range(h)]
    n = h * w
    a = draw(st.integers(0, n - 1))
    b = draw(st.integers(0, n - 2))
    if b >= a:
        b += 1
    ci, cj = divmod(a, w)
    di, dj = divmod(b, w)
    grid[ci][cj] = "."
    grid[di][dj] = "."
    rows = ["".join(r) for r in grid]
    return _fmt(h, w, (ci + 1, cj + 1), (di + 1, dj + 1), rows)


def inputs():
    return _gen()
