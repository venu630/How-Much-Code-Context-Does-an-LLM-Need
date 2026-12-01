import string
from hypothesis import strategies as st

LETTERS = string.ascii_uppercase
DIGITS = string.digits

EXAMPLES = [
    # sample input
    "7 4\n9R2A993\n0E314A0\n8A900DE\n820R037\n6 7\nJH03HE\nID7722\n0DA1AH\n30C9G5\n99971A\nCA7EAI\nAHLBEM\n20 2\nA1234567891234CBDEGH\nBDEDF908034265091499\n0 0\n",
    # 1x1 grid with a non-zero digit
    "1 1\n5\n0 0\n",
    # single column, then single row with letters and zeros
    "1 3\n0\n0\n7\n3 1\nA0B\n0 0\n",
    "3 1\nA1B\n0 0\n",
    # leading zeros must be suppressed
    "4 4\n0000\n0000\n0001\n0000\n0 0\n",
    # all nines, square grid
    "10 10\n" + ("9" * 10 + "\n") * 10 + "0 0\n",
    # long thin grid at the W+H limit
    "69 1\n" + ("1234567890" * 7)[:69] + "\n0 0\n",
    "1 69\n" + "".join(c + "\n" for c in ("9876543210" * 7)[:69]) + "0 0\n",
    # checkerboard of digits and letters
    "6 6\n" + "".join(
        "".join(("A" if (i + j) % 2 else str((i * 6 + j) % 10)) for j in range(6)) + "\n"
        for i in range(6)
    ) + "0 0\n",
    # moderately large grid with a few letters scattered in
    "20 20\n" + "".join(
        "".join(
            "Z" if (i * 7 + j * 3) % 11 == 0 else str((i * 13 + j * 7) % 10)
            for j in range(20)
        ) + "\n"
        for i in range(20)
    ) + "0 0\n",
]


@st.composite
def _dataset(draw):
    shape = draw(st.sampled_from(["small", "medium", "thin_row", "thin_col"]))
    if shape == "small":
        W = draw(st.integers(1, 6))
        H = draw(st.integers(1, 6))
    elif shape == "medium":
        W = draw(st.integers(1, 18))
        H = draw(st.integers(1, 18))
    elif shape == "thin_row":
        W = draw(st.integers(1, 69))
        H = draw(st.integers(1, min(3, 70 - W)))
    else:
        H = draw(st.integers(1, 69))
        W = draw(st.integers(1, min(3, 70 - H)))

    mode = draw(st.sampled_from(["digits", "mixed", "zeros", "letters_heavy", "small_digits"]))
    if mode == "digits":
        cell = st.sampled_from(DIGITS)
    elif mode == "mixed":
        cell = st.one_of(st.sampled_from(DIGITS), st.sampled_from(LETTERS))
    elif mode == "zeros":
        cell = st.sampled_from("0000001A")
    elif mode == "letters_heavy":
        cell = st.sampled_from(LETTERS + "0123456789")
    else:
        cell = st.sampled_from("0129AB")

    grid = [[draw(cell) for _ in range(W)] for _ in range(H)]

    # guarantee at least one non-zero digit
    r = draw(st.integers(0, H - 1))
    c = draw(st.integers(0, W - 1))
    grid[r][c] = draw(st.sampled_from("123456789"))

    return "%d %d\n" % (W, H) + "".join("".join(row) + "\n" for row in grid)


def inputs():
    @st.composite
    def _all(draw):
        n = draw(st.integers(1, 3))
        parts = [draw(_dataset()) for _ in range(n)]
        return "".join(parts) + "0 0\n"

    return _all()
