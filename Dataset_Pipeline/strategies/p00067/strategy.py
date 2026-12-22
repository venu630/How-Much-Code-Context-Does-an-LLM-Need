from hypothesis import strategies as st

SAMPLE = """111100001111
111000001111
110000001111
100000001111
000100010000
000000111000
000001111100
100011111110
110001111100
111000111000
111100010000
000000000000

010001111100
110010000010
010010000001
010000000001
010000000110
010000111000
010000000100
010000000010
010000000001
010010000001
010010000010
111001111100

000000000000
111111111111
100010100001
100010100001
100010100001
100010100001
100100100101
101000011101
100000000001
100000000001
111111111111
100000000001
"""


def _fmt(grids):
    # datasets separated by exactly one blank line; single trailing newline
    return "\n\n".join("\n".join(g) for g in grids) + "\n"


def _zeros():
    return ["0" * 12 for _ in range(12)]


def _ones():
    return ["1" * 12 for _ in range(12)]


def _checker(p):
    return ["".join("1" if (r + c) % 2 == p else "0" for c in range(12)) for r in range(12)]


def _stripes():
    return ["1" * 12 if r % 2 == 0 else "0" * 12 for r in range(12)]


def _corners():
    g = [["0"] * 12 for _ in range(12)]
    for r, c in [(0, 0), (0, 11), (11, 0), (11, 11)]:
        g[r][c] = "1"
    return ["".join(x) for x in g]


EXAMPLES = [
    SAMPLE,
    _fmt([_zeros()]),
    _fmt([_ones()]),
    _fmt([_checker(0)]),
    _fmt([_checker(1), _stripes(), _corners()]),
    _fmt([_zeros(), _ones()] * 10),
    _fmt([_checker(0), _checker(1)] * 10),
]


@st.composite
def _grid(draw):
    mode = draw(st.integers(0, 5))
    if mode == 0:
        return draw(st.sampled_from([_zeros(), _ones(), _checker(0), _checker(1), _stripes(), _corners()]))
    density = draw(st.integers(0, 100))
    cells = draw(st.lists(st.integers(0, 99), min_size=144, max_size=144))
    rows = []
    for r in range(12):
        rows.append("".join("1" if cells[r * 12 + c] < density else "0" for c in range(12)))
    return rows


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 20))
    grids = [draw(_grid()) for _ in range(n)]
    return _fmt(grids)


def inputs():
    return _inputs()
