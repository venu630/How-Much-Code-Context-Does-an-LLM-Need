import hypothesis.strategies as st


def _fmt_dataset(w, h, hor, ver):
    # hor: list of h rows, each w-1 ints; ver: list of h-1 rows, each w ints
    lines = ["%d %d" % (w, h)]
    for y in range(h):
        lines.append(" " + " ".join(str(v) for v in hor[y]))
        if y < h - 1:
            lines.append(" ".join(str(v) for v in ver[y]))
    return lines


def _full(w, h, val):
    hor = [[val] * (w - 1) for _ in range(h)]
    ver = [[val] * w for _ in range(h - 1)]
    return hor, ver


def _pattern(w, h):
    hor = [[1 if (x * 7 + y * 3) % 5 == 0 else 0 for x in range(w - 1)] for y in range(h)]
    ver = [[1 if (x * 3 + y * 11) % 4 == 0 else 0 for x in range(w)] for y in range(h - 1)]
    return hor, ver


def _snake(w, h):
    # vertical walls everywhere except alternating ends -> long serpentine path
    hor = [[0] * (w - 1) for _ in range(h)]
    ver = []
    for y in range(h - 1):
        row = [1] * w
        if y % 2 == 0:
            row[w - 1] = 0
        else:
            row[0] = 0
        ver.append(row)
    return hor, ver


SAMPLE = """2 3
 1
0 1
 0
1 0
 1
9 4
 1 0 1 0 0 0 0 0
0 1 1 0 1 1 0 0 0
 1 0 1 1 0 0 0 0
0 0 0 0 0 0 0 1 1
 0 0 0 1 0 0 1 1
0 0 0 0 1 1 0 0 0
 0 0 0 0 0 0 1 0
12 5
 1 0 0 0 0 0 0 0 0 0 0
0 0 0 1 1 0 0 0 0 0 0 0
 1 0 1 0 0 0 0 0 0 0 0
0 0 0 0 0 0 1 1 0 0 0 0
 0 0 1 0 0 1 0 1 0 0 0
0 0 0 1 1 0 1 1 0 1 1 0
 0 0 0 0 0 1 0 0 1 0 0
0 0 0 0 0 0 0 0 0 0 0 0
 0 0 0 0 0 0 0 0 1 0 0
0 0
"""


def _build(datasets):
    lines = []
    for (w, h, hv) in datasets:
        lines += _fmt_dataset(w, h, hv[0], hv[1])
    lines.append("0 0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    _build([(2, 2, _full(2, 2, 0))]),
    _build([(2, 2, _full(2, 2, 1))]),
    _build([(30, 30, _full(30, 30, 0))]),
    _build([(30, 30, _pattern(30, 30)), (2, 30, _pattern(2, 30)), (30, 2, _pattern(30, 2))]),
    _build([(30, 30, _snake(30, 30)), (5, 7, _snake(5, 7))]),
    _build([(3, 4, _pattern(3, 4)), (4, 3, _full(4, 3, 1)), (2, 2, _full(2, 2, 0))]),
]


@st.composite
def _dataset(draw):
    w = draw(st.one_of(st.integers(2, 4), st.integers(2, 30), st.sampled_from([2, 30])))
    h = draw(st.one_of(st.integers(2, 4), st.integers(2, 30), st.sampled_from([2, 30])))
    thr = draw(st.sampled_from([0, 1, 2, 3, 4, 5, 7, 10]))  # wall if digit < thr
    cell = st.integers(0, 9).map(lambda d: 1 if d < thr else 0)
    hor = [draw(st.lists(cell, min_size=w - 1, max_size=w - 1)) for _ in range(h)]
    ver = [draw(st.lists(cell, min_size=w, max_size=w)) for _ in range(h - 1)]
    return (w, h, (hor, ver))


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 4))
    ds = [draw(_dataset()) for _ in range(n)]
    return _build(ds)


def inputs():
    return _inputs()
