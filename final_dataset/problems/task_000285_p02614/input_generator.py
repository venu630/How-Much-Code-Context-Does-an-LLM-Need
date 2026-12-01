from hypothesis import strategies as st

EXAMPLES = [
    "2 3 2\n..#\n###\n",
    "2 3 4\n..#\n###\n",
    "2 2 3\n##\n##\n",
    "6 6 8\n..##..\n.#..#.\n#....#\n######\n#....#\n#....#\n",
    "1 1 1\n#\n",
    "1 1 1\n.\n",
    "6 6 36\n######\n######\n######\n######\n######\n######\n",
    "6 6 1\n......\n......\n......\n......\n......\n......\n",
    "3 5 4\n#.#.#\n.#.#.\n#.#.#\n",
    "6 1 3\n#\n#\n.\n#\n.\n#\n",
]


@st.composite
def _grid(draw):
    H = draw(st.integers(min_value=1, max_value=6))
    W = draw(st.integers(min_value=1, max_value=6))
    mode = draw(st.sampled_from(["rand", "dense", "sparse", "all", "none"]))
    if mode == "all":
        cells = [["#"] * W for _ in range(H)]
    elif mode == "none":
        cells = [["."] * W for _ in range(H)]
    else:
        if mode == "dense":
            ch = st.sampled_from(["#", "#", "#", "."])
        elif mode == "sparse":
            ch = st.sampled_from(["#", ".", ".", "."])
        else:
            ch = st.sampled_from(["#", "."])
        cells = [[draw(ch) for _ in range(W)] for _ in range(H)]
    black = sum(r.count("#") for r in cells)
    kmode = draw(st.sampled_from(["any", "lowblack", "edge"]))
    if kmode == "lowblack" and black >= 1:
        K = draw(st.integers(min_value=1, max_value=black))
    elif kmode == "edge":
        K = draw(st.sampled_from([1, H * W]))
    else:
        K = draw(st.integers(min_value=1, max_value=H * W))
    lines = ["%d %d %d" % (H, W, K)] + ["".join(r) for r in cells]
    return "\n".join(lines) + "\n"


def inputs():
    return _grid()
