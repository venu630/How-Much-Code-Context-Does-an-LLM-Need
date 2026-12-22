import hypothesis.strategies as st

EXAMPLES = [
    "3 3\nS.o\n.o.\no.T\n",
    "3 4\nS...\n.oo.\n...T\n",
    "4 3\n.S.\n.o.\n.o.\n.T.\n",
    "10 10\n.o...o..o.\n....o.....\n....oo.oo.\n..oooo..o.\n....oo....\n..o..o....\no..o....So\no....T....\n....o.....\n........oo\n",
    "2 2\nST\n..\n",
    "2 2\nS.\n.T\n",
    "2 2\nSo\noT\n",
    "5 5\nSoooo\nooooo\nooooo\nooooo\nooooT\n",
    "3 2\nS.\n..\nT.\n",
    "30 30\n" + "".join(
        ("S" + "o" * 29 if i == 0 else ("o" * 29 + "T" if i == 29 else "o" * 30)) + "\n"
        for i in range(30)
    ),
]


@st.composite
def _grid(draw):
    H = draw(st.integers(2, 40))
    W = draw(st.integers(2, 40))
    if draw(st.booleans()):
        H = draw(st.integers(2, 8))
        W = draw(st.integers(2, 8))
    density = draw(st.sampled_from([0.0, 0.1, 0.3, 0.5, 0.8, 1.0]))
    mode = draw(st.sampled_from(["any", "any", "any", "row", "col"]))
    sr = draw(st.integers(0, H - 1))
    sc = draw(st.integers(0, W - 1))
    if mode == "row":
        tr = sr
        tc = draw(st.integers(0, W - 1).filter(lambda c: c != sc))
    elif mode == "col":
        tc = sc
        tr = draw(st.integers(0, H - 1).filter(lambda r: r != sr))
    else:
        tr = draw(st.integers(0, H - 1))
        tc = draw(st.integers(0, W - 1))
        if (tr, tc) == (sr, sc):
            tc = (sc + 1) % W
    thr = int(density * 1000)
    vals = draw(st.lists(st.integers(0, 999), min_size=H * W, max_size=H * W))
    rows = []
    for i in range(H):
        row = []
        for j in range(W):
            if (i, j) == (sr, sc):
                row.append("S")
            elif (i, j) == (tr, tc):
                row.append("T")
            else:
                row.append("o" if vals[i * W + j] < thr else ".")
        rows.append("".join(row))
    return "%d %d\n" % (H, W) + "\n".join(rows) + "\n"


def inputs():
    return _grid()
