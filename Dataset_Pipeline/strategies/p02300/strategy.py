# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10000


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join(f"{x} {y}\n" for x, y in pts)


EXAMPLES = [
    "7\n2 1\n0 0\n1 2\n2 2\n4 2\n1 3\n3 3\n",
    "4\n0 0\n2 2\n0 2\n0 1\n",
    "3\n0 0\n1 0\n0 1\n",
    "3\n-10000 -10000\n10000 -10000\n10000 10000\n",
    "5\n0 0\n1 1\n2 2\n3 3\n4 4\n",
    "4\n-10000 -10000\n10000 -10000\n10000 10000\n-10000 10000\n",
    _fmt([(x, y) for x in range(5) for y in range(5)]),
    "6\n0 0\n2 0\n4 0\n4 2\n2 2\n0 2\n",
]


@st.composite
def _random_pts(draw):
    r = draw(st.sampled_from([2, 5, 20, 100, LIM]))
    n = draw(st.integers(3, 200))
    maxn = (2 * r + 1) ** 2
    n = min(n, maxn)
    coord = st.integers(-r, r)
    pts = draw(st.lists(st.tuples(coord, coord), min_size=n, max_size=n, unique=True))
    return pts


@st.composite
def _rect_pts(draw):
    x0 = draw(st.integers(-LIM, LIM - 1))
    y0 = draw(st.integers(-LIM, LIM - 1))
    w = draw(st.integers(1, min(50, LIM - x0)))
    h = draw(st.integers(1, min(50, LIM - y0)))
    cands = []
    for x in range(x0, x0 + w + 1):
        cands.append((x, y0))
        cands.append((x, y0 + h))
    for y in range(y0 + 1, y0 + h):
        cands.append((x0, y))
        cands.append((x0 + w, y))
    cands = list(dict.fromkeys(cands))
    interior = [(x, y) for x in range(x0 + 1, x0 + w) for y in range(y0 + 1, y0 + h)][:100]
    corners = [(x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)]
    sel = draw(st.lists(st.sampled_from(cands), max_size=60, unique=True))
    ins = draw(st.lists(st.sampled_from(interior), max_size=40, unique=True)) if interior else []
    pts = list(dict.fromkeys(corners + sel + ins))
    perm = draw(st.permutations(pts))
    return list(perm)


@st.composite
def _line_pts(draw):
    dx = draw(st.integers(-3, 3))
    dy = draw(st.integers(-3, 3))
    if dx == 0 and dy == 0:
        dx = 1
    x0 = draw(st.integers(-100, 100))
    y0 = draw(st.integers(-100, 100))
    ks = draw(st.lists(st.integers(-30, 30), min_size=3, max_size=40, unique=True))
    return [(x0 + k * dx, y0 + k * dy) for k in ks]


@st.composite
def _gen(draw):
    pts = draw(st.one_of(_random_pts(), _random_pts(), _rect_pts(), _line_pts()))
    return _fmt(pts)


def inputs():
    return _gen()
