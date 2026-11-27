# MASK_UNREACHABLE
from hypothesis import strategies as st
import string


def _grid(h, w, r, c, filler="snake"):
    rows = []
    for i in range(h):
        row = []
        for j in range(w):
            row.append("snuke" if (i, j) == (r, c) else filler)
        rows.append(" ".join(row))
    return "%d %d\n" % (h, w) + "\n".join(rows) + "\n"


EXAMPLES = [
    _grid(15, 10, 5, 7),
    "1 1\nsnuke\n",
    _grid(26, 26, 25, 25),
    _grid(26, 26, 0, 0, "snuka"),
    _grid(1, 26, 0, 25, "aaaaa"),
    _grid(26, 1, 13, 0, "zzzzz"),
    _grid(3, 4, 2, 0, "snukf"),
]

_SIMILAR = ["snake", "snuka", "snukz", "anuke", "snuk" + "e"[:0] + "s", "suke" + "n", "nukes", "aaaaa", "zzzzz"]

_rand_word = st.text(alphabet=string.ascii_lowercase, min_size=5, max_size=5).filter(lambda s: s != "snuke")
_word = st.one_of(st.sampled_from([s for s in _SIMILAR if len(s) == 5 and s != "snuke"]), _rand_word)


@st.composite
def _gen(draw):
    h = draw(st.one_of(st.integers(1, 26), st.sampled_from([1, 26])))
    w = draw(st.one_of(st.integers(1, 26), st.sampled_from([1, 26])))
    r = draw(st.integers(0, h - 1))
    c = draw(st.integers(0, w - 1))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        fill = draw(_word)
        cells = [[fill] * w for _ in range(h)]
    else:
        cells = [[draw(_word) for _ in range(w)] for _ in range(h)]
    cells[r][c] = "snuke"
    return "%d %d\n" % (h, w) + "\n".join(" ".join(row) for row in cells) + "\n"


def inputs():
    return _gen()
