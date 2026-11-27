import hypothesis.strategies as st


def _fmt(H, W, K, x1, y1, x2, y2, grid):
    lines = [f"{H} {W} {K}", f"{x1} {y1} {x2} {y2}"]
    lines += ["".join(r) for r in grid]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 5 2\n3 2 3 4\n.....\n.@..@\n..@..\n",
    "1 6 4\n1 1 1 6\n......\n",
    "3 3 1\n2 1 2 3\n.@.\n.@.\n.@.\n",
    "1 2 1\n1 1 1 2\n..\n",
    "2 1 1000000\n2 1 1 1\n.\n.\n",
    "5 5 1000000\n1 1 5 5\n.....\n.@@@.\n.@.@.\n.@@@.\n.....\n",
    "4 4 3\n1 1 3 3\n....\n.@@.\n.@..\n....\n",
    "10 10 1\n1 1 10 10\n" + "\n".join(["." * 10] * 10) + "\n",
    "3 3 2\n2 2 1 1\n@@@\n@.@\n@@@\n".replace("@@@\n@.@\n@@@", ".@@\n@.@\n@@@"),
]


@st.composite
def _gen(draw):
    H = draw(st.integers(1, 15))
    W = draw(st.integers(1, 15))
    if H * W < 2:
        if draw(st.booleans()):
            H = 2
        else:
            W = 2
    K = draw(st.one_of(st.integers(1, 5), st.integers(1, 20),
                       st.sampled_from([1, 2, 1000000]), st.integers(1, 1000000)))
    density = draw(st.sampled_from([0.0, 0.1, 0.25, 0.4, 0.6]))
    thr = int(density * 100)
    cells = draw(st.lists(st.integers(0, 99), min_size=H * W, max_size=H * W))
    grid = [["@" if cells[i * W + j] < thr else "." for j in range(W)] for i in range(H)]
    a = draw(st.integers(0, H * W - 1))
    b = draw(st.integers(0, H * W - 2))
    if b >= a:
        b += 1
    x1, y1 = divmod(a, W)
    x2, y2 = divmod(b, W)
    grid[x1][y1] = "."
    grid[x2][y2] = "."
    return _fmt(H, W, K, x1 + 1, y1 + 1, x2 + 1, y2 + 1, grid)


def inputs():
    return _gen()
