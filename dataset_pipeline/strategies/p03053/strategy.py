import hypothesis.strategies as st


def _fmt(h, w, grid):
    return "%d %d\n" % (h, w) + "\n".join(grid) + "\n"


EXAMPLES = [
    "3 3\n...\n.#.\n...\n",
    "6 6\n..#..#\n......\n#..#..\n......\n.#....\n....#.\n",
    "1 1\n#\n",
    "1 5\n#....\n",
    "5 1\n.\n.\n.\n.\n#\n",
    "2 2\n##\n##\n",
    _fmt(30, 30, ["#" + "." * 29] + ["." * 30] * 29),
    _fmt(40, 40, ["#" * 40 for _ in range(40)]),
    _fmt(20, 35, ["." * 35 for _ in range(10)] + ["." * 17 + "#" + "." * 17] + ["." * 35 for _ in range(9)]),
]


@st.composite
def _grid(draw):
    h = draw(st.integers(1, 40))
    w = draw(st.integers(1, 40))
    mode = draw(st.sampled_from(["random", "single", "corner", "dense", "sparse"]))
    if mode == "random":
        p = draw(st.integers(1, 99))
        cells = draw(st.lists(st.integers(0, 99), min_size=h * w, max_size=h * w))
        b = [c < p for c in cells]
    elif mode == "dense":
        cells = draw(st.lists(st.integers(0, 9), min_size=h * w, max_size=h * w))
        b = [c < 8 for c in cells]
    elif mode == "sparse":
        cells = draw(st.lists(st.integers(0, 99), min_size=h * w, max_size=h * w))
        b = [c < 3 for c in cells]
    else:
        b = [False] * (h * w)
    if mode == "corner":
        ci = draw(st.sampled_from([0, h - 1]))
        cj = draw(st.sampled_from([0, w - 1]))
        b[ci * w + cj] = True
    if not any(b):
        i = draw(st.integers(0, h - 1))
        j = draw(st.integers(0, w - 1))
        b[i * w + j] = True
    grid = ["".join("#" if b[i * w + j] else "." for j in range(w)) for i in range(h)]
    return _fmt(h, w, grid)


def inputs():
    return _grid()
