# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n#.#\n.#.\n#.#\n#.\n.#\n",
    "4 1\n....\n....\n....\n....\n#\n",
    "1 1\n#\n#\n",
    "1 1\n.\n#\n",
    "2 2\n#.\n.#\n#.\n.#\n",
    "50 50\n" + ("#" * 50 + "\n") * 50 + ("#" * 50 + "\n") * 50,
    "50 1\n" + ("." * 50 + "\n") * 50 + ".\n",
    "50 25\n" + (("#." * 25) + "\n") * 50 + (("#." * 12 + "#") + "\n") * 25,
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 50))
    m = draw(st.integers(1, n))
    p = draw(st.sampled_from([0.1, 0.5, 0.9]))
    cell = st.sampled_from(["#", "."]) if p == 0.5 else (
        st.sampled_from(["#", ".", ".", ".", ".", ".", ".", ".", ".", "."]) if p == 0.1
        else st.sampled_from([".", "#", "#", "#", "#", "#", "#", "#", "#", "#"]))
    A = [[draw(cell) for _ in range(n)] for _ in range(n)]
    mode = draw(st.integers(0, 2))
    if mode == 0:
        B = [[draw(cell) for _ in range(m)] for _ in range(m)]
    else:
        sy = draw(st.integers(0, n - m))
        sx = draw(st.integers(0, n - m))
        B = [[A[sy + y][sx + x] for x in range(m)] for y in range(m)]
        if mode == 2:
            y = draw(st.integers(0, m - 1))
            x = draw(st.integers(0, m - 1))
            B[y][x] = "#" if B[y][x] == "." else "."
    lines = [f"{n} {m}"] + ["".join(r) for r in A] + ["".join(r) for r in B]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
