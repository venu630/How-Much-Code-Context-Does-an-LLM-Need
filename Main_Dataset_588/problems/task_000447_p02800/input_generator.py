import hypothesis.strategies as st

EXAMPLES = [
    "2 2\n#.\n.#\n",
    "3 3\n...\n...\n...\n",
    "2 4\n#...\n...#\n",
    "1 1\n.\n",
    "1 1\n#\n",
    "10 1\n#\n.\n#\n.\n.\n#\n#\n.\n#\n.\n",
    "1 10\n#.#..##.#.\n",
    "5 5\n#.#.#\n.#.#.\n#.#.#\n.#.#.\n#.#.#\n",
    "5 6\n######\n#....#\n#.##.#\n#....#\n######\n",
    "4 4\n####\n####\n####\n####\n",
]


@st.composite
def _grid(draw):
    H = draw(st.integers(min_value=1, max_value=10))
    maxw = max(1, min(10, 11 - H))
    W = draw(st.integers(min_value=1, max_value=maxw))
    mode = draw(st.sampled_from(["random", "uniform", "rows", "checker", "sparse"]))
    if mode == "random":
        rows = [
            "".join(draw(st.lists(st.sampled_from(".#"), min_size=W, max_size=W)))
            for _ in range(H)
        ]
    elif mode == "uniform":
        c = draw(st.sampled_from(".#"))
        rows = [c * W for _ in range(H)]
    elif mode == "rows":
        rows = [draw(st.sampled_from(".#")) * W for _ in range(H)]
    elif mode == "checker":
        rows = [
            "".join("#" if (i + j) % 2 == 0 else "." for j in range(W))
            for i in range(H)
        ]
    else:
        base = draw(st.sampled_from(".#"))
        other = "#" if base == "." else "."
        cells = [[base] * W for _ in range(H)]
        k = draw(st.integers(min_value=0, max_value=3))
        for _ in range(k):
            i = draw(st.integers(min_value=0, max_value=H - 1))
            j = draw(st.integers(min_value=0, max_value=W - 1))
            cells[i][j] = other
        rows = ["".join(r) for r in cells]
    return f"{H} {W}\n" + "\n".join(rows) + "\n"


def inputs():
    return _grid()
