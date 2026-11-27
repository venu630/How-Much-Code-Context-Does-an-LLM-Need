from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n.##\n.#.\n##.\n",
    "2 2\n#.\n.#\n",
    "4 4\n..##\n#...\n###.\n###.\n",
    "5 5\n.#.#.\n#.#.#\n.#.#.\n#.#.#\n.#.#.\n",
    "2 2\n##\n##\n",
    "2 2\n..\n..\n",
    "6 6\n######\n######\n######\n######\n######\n######\n",
    "8 8\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n",
    "10 10\n..........\n.########.\n.#......#.\n.#.####.#.\n.#.#..#.#.\n.#.#..#.#.\n.#.####.#.\n.#......#.\n.########.\n..........\n",
]


@st.composite
def _grid(draw):
    n = draw(st.integers(min_value=2, max_value=9))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        p = st.sampled_from(".#")
        rows = ["".join(draw(st.lists(p, min_size=n, max_size=n))) for _ in range(n)]
    elif mode == 1:
        c = draw(st.sampled_from(".#"))
        rows = [c * n for _ in range(n)]
    elif mode == 2:
        off = draw(st.integers(0, 1))
        rows = ["".join("#" if (i + j + off) % 2 else "." for j in range(n)) for i in range(n)]
    elif mode == 3:
        # mostly black with sparse white
        rows = []
        for _ in range(n):
            rows.append("".join(draw(st.lists(st.sampled_from("####."), min_size=n, max_size=n))))
    else:
        rows = []
        for _ in range(n):
            rows.append("".join(draw(st.lists(st.sampled_from("....#"), min_size=n, max_size=n))))
    return "%d %d\n" % (n, n) + "\n".join(rows) + "\n"


def inputs():
    return _grid()
