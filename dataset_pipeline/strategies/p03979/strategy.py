from hypothesis import strategies as st

EXAMPLES = [
    "1 1\nX\n",
    "3 3\n...\n.X.\n...\n",
    "3 3\nX..\n...\n...\n",
    "5 5\n.....\n.X.X.\n.....\n.X.X.\n.....\n",
    "4 6\n......\n.XXXX.\n.XXXX.\n......\n",
    "1 100\n" + "." * 49 + "X" + "." * 50 + "\n",
    "100 1\n" + ".\n" * 50 + "X\n" + ".\n" * 49,
    "30 30\n" + "." * 30 + "\n" + "".join("." + ("X." * 14) + "\n" for _ in range(28)) + "." * 30 + "\n",
    "7 7\n.......\n.X...X.\n.......\n...X...\n.......\n.X...X.\n.......\n",
    "3 5\n.....\n.XXX.\n.....\n",
]


@st.composite
def _grid(draw):
    H = draw(st.integers(1, 30))
    W = draw(st.integers(1, 30))
    mode = draw(st.sampled_from(["interior", "interior", "interior", "any", "sparse", "dense"]))
    if mode == "sparse":
        p = 0.05
    elif mode == "dense":
        p = 0.7
    else:
        p = draw(st.sampled_from([0.1, 0.2, 0.3, 0.5]))
    thresh = int(p * 100)
    vals = draw(st.lists(st.integers(0, 99), min_size=H * W, max_size=H * W))
    g = [['.'] * W for _ in range(H)]
    for i in range(H):
        for j in range(W):
            border = i == 0 or i == H - 1 or j == 0 or j == W - 1
            if mode == "interior" and border and H > 2 and W > 2:
                continue
            if vals[i * W + j] < thresh:
                g[i][j] = 'X'
    if not any('X' in row for row in g):
        if H > 2 and W > 2:
            i = draw(st.integers(1, H - 2))
            j = draw(st.integers(1, W - 2))
        else:
            i = draw(st.integers(0, H - 1))
            j = draw(st.integers(0, W - 1))
        g[i][j] = 'X'
    return "%d %d\n" % (H, W) + "".join("".join(r) + "\n" for r in g)


def inputs():
    return _grid()
