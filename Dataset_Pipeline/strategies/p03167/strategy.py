import hypothesis.strategies as st


def _fmt(h, w, rows):
    return f"{h} {w}\n" + "\n".join(rows) + "\n"


EXAMPLES = [
    "3 4\n...#\n.#..\n....\n",
    "5 2\n..\n#.\n..\n.#\n..\n",
    "5 5\n..#..\n.....\n#...#\n.....\n..#..\n",
    "20 20\n" + "\n".join(["." * 20] * 20) + "\n",
    "2 2\n..\n..\n",
    "2 2\n.#\n#.\n",
    "2 2\n.#\n..\n",
    "100 100\n" + "\n".join(["." * 100] * 100) + "\n",
    "2 100\n" + "." * 100 + "\n" + "#" * 99 + ".\n",
    "100 2\n" + "\n".join([".#"] * 99 + [".."]) + "\n",
]


@st.composite
def _grid(draw):
    h = draw(st.integers(min_value=2, max_value=60))
    w = draw(st.integers(min_value=2, max_value=60))
    mode = draw(st.sampled_from(["empty", "sparse", "medium", "dense", "pattern"]))
    if mode == "empty":
        p = 0
    elif mode == "sparse":
        p = 10
    elif mode == "medium":
        p = 30
    elif mode == "dense":
        p = 60
    else:
        p = -1

    rows = []
    if p == -1:
        k = draw(st.integers(min_value=2, max_value=5))
        r = draw(st.integers(min_value=0, max_value=k - 1))
        for i in range(h):
            rows.append("".join("#" if (i + j) % k == r else "." for j in range(w)))
    elif p == 0:
        rows = ["." * w for _ in range(h)]
    else:
        bits = draw(st.lists(st.integers(min_value=0, max_value=99),
                             min_size=h * w, max_size=h * w))
        for i in range(h):
            rows.append("".join("#" if bits[i * w + j] < p else "." for j in range(w)))

    rows = [list(r) for r in rows]
    rows[0][0] = "."
    rows[h - 1][w - 1] = "."
    rows = ["".join(r) for r in rows]
    return _fmt(h, w, rows)


def inputs():
    return _grid()
