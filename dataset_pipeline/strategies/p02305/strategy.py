# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 1 1\n6 2 2\n",
    "1 2 1\n4 2 2\n",
    "1 2 1\n3 2 2\n",
    "0 0 1\n1 0 2\n",
    "0 0 1\n0 0 2\n",
    "-1000 -1000 1000\n1000 1000 1000\n",
    "0 0 500\n300 400 500\n",
    "0 0 1000\n300 400 500\n",
    "0 0 1000\n0 0 1\n",
    "-1000 1000 1\n1000 -1000 1\n",
]

TRIPLES = [(1, 0, 1), (0, 1, 1), (3, 4, 5), (4, 3, 5), (5, 12, 13),
           (12, 5, 13), (8, 15, 17), (6, 8, 10), (7, 24, 25), (20, 21, 29)]


def _fmt(a, b):
    return "%d %d %d\n%d %d %d\n" % (a + b)


@st.composite
def _targeted(draw):
    x1 = draw(st.integers(-1000, 1000))
    y1 = draw(st.integers(-1000, 1000))
    r1 = draw(st.integers(1, 1000))
    a, b, c = draw(st.sampled_from(TRIPLES))
    sx = draw(st.sampled_from([1, -1]))
    sy = draw(st.sampled_from([1, -1]))
    k = draw(st.integers(0, 400))
    while True:
        x2 = x1 + sx * a * k
        y2 = y1 + sy * b * k
        if -1000 <= x2 <= 1000 and -1000 <= y2 <= 1000:
            break
        k //= 2
    d = c * k
    mode = draw(st.sampled_from(["ext", "int_big", "int_small", "rand"]))
    if mode == "ext":
        r2 = d - r1
    elif mode == "int_big":
        r2 = r1 + d
    elif mode == "int_small":
        r2 = r1 - d
    else:
        r2 = draw(st.integers(1, 1000))
    if not (1 <= r2 <= 1000):
        r2 = draw(st.integers(1, 1000))
    if x1 == x2 and y1 == y2 and r1 == r2:
        r2 = r1 + 1 if r1 < 1000 else r1 - 1
    if draw(st.booleans()):
        return _fmt((x2, y2, r2), (x1, y1, r1))
    return _fmt((x1, y1, r1), (x2, y2, r2))


@st.composite
def _random(draw):
    small = draw(st.booleans())
    lo, hi = (-10, 10) if small else (-1000, 1000)
    rhi = 10 if small else 1000
    x1 = draw(st.integers(lo, hi))
    y1 = draw(st.integers(lo, hi))
    r1 = draw(st.integers(1, rhi))
    x2 = draw(st.integers(lo, hi))
    y2 = draw(st.integers(lo, hi))
    r2 = draw(st.integers(1, rhi))
    if x1 == x2 and y1 == y2 and r1 == r2:
        r2 = r1 + 1 if r1 < 1000 else r1 - 1
    return _fmt((x1, y1, r1), (x2, y2, r2))


@st.composite
def _concentric(draw):
    x = draw(st.integers(-1000, 1000))
    y = draw(st.integers(-1000, 1000))
    r1 = draw(st.integers(1, 1000))
    r2 = draw(st.integers(1, 1000).filter(lambda v: v != r1))
    return _fmt((x, y, r1), (x, y, r2))


def inputs():
    return st.one_of(_targeted(), _targeted(), _random(), _concentric())
