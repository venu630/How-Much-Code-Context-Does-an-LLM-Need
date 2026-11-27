import hypothesis.strategies as st


def _grid_str(h, w, rows):
    return "%d %d\n" % (h, w) + "\n".join(rows) + "\n"


def _ensure_two(grid, h, w):
    cnt = sum(r.count("B") for r in grid)
    if cnt < 2:
        grid[0][0] = "B"
        grid[h - 1][w - 1] = "B"
    return grid


def _lcg_grid(h, w, seed, thresh):
    # thresh in [0,1000]: probability*1000 of 'B'
    x = seed & 0xFFFFFFFF
    grid = []
    for i in range(h):
        row = []
        for j in range(w):
            x = (x * 1103515245 + 12345) & 0x7FFFFFFF
            row.append("B" if (x >> 8) % 1000 < thresh else ".")
        grid.append(row)
    return grid


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        # small explicit grid
        h = draw(st.integers(2, 8))
        w = draw(st.integers(2, 8))
        cells = draw(st.lists(st.sampled_from("B.."), min_size=h * w, max_size=h * w))
        grid = [cells[i * w:(i + 1) * w] for i in range(h)]
    elif mode == 1:
        # medium sparse
        h = draw(st.integers(2, 60))
        w = draw(st.integers(2, 60))
        seed = draw(st.integers(0, 2**31 - 1))
        thresh = draw(st.integers(5, 300))
        grid = _lcg_grid(h, w, seed, thresh)
    elif mode == 2:
        # dense large -> many B's (n >= 1000 path)
        h = draw(st.integers(50, 100))
        w = draw(st.integers(50, 100))
        seed = draw(st.integers(0, 2**31 - 1))
        thresh = draw(st.integers(450, 1000))
        grid = _lcg_grid(h, w, seed, thresh)
    elif mode == 3:
        # very dense medium grid near threshold
        h = draw(st.integers(32, 60))
        w = draw(st.integers(32, 60))
        seed = draw(st.integers(0, 2**31 - 1))
        thresh = draw(st.integers(600, 1000))
        grid = _lcg_grid(h, w, seed, thresh)
    else:
        # thin/long grids, possibly collinear many points
        if draw(st.booleans()):
            h = draw(st.integers(2, 4))
            w = draw(st.integers(200, 1000))
        else:
            h = draw(st.integers(200, 1000))
            w = draw(st.integers(2, 4))
        if h * (w + 1) > 20000 or w * (h + 1) > 20000:
            pass
        seed = draw(st.integers(0, 2**31 - 1))
        thresh = draw(st.integers(100, 1000))
        grid = _lcg_grid(h, w, seed, thresh)
    grid = _ensure_two(grid, h, w)
    return _grid_str(h, w, ["".join(r) for r in grid])


def inputs():
    return _gen()


EXAMPLES = [
    "3 3\nB.B\n..B\n.BB\n",
    "4 3\nB..\nB..\n...\n...\n",
    "6 6\n...B..\nB.B.B.\n.B.B.B\n...B.B\n.B..B.\n..B...\n",
    "2 2\nBB\nBB\n",
    "2 1000\n" + "B" * 1000 + "\n" + "." * 1000 + "\n",
    "40 40\n" + "\n".join(["B" * 40] * 40) + "\n",
    "100 100\n" + "\n".join(
        "".join("B" if (i + j) % 2 == 0 else "." for j in range(100)) for i in range(100)
    ) + "\n",
    "50 50\n" + "\n".join(
        "".join("B" if (i in (0, 49) or j in (0, 49) or (i * 7 + j * 3) % 5 < 3) else "." for j in range(50))
        for i in range(50)
    ) + "\n",
    "2 2\nB.\n.B\n",
    "35 35\n" + "\n".join(
        "".join("." if (i, j) in ((0, 0), (34, 34)) else "B" for j in range(35)) for i in range(35)
    ) + "\n",
]
