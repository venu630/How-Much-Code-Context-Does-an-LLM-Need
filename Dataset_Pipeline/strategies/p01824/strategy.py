# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2 2 1\n0 0 0\n",
    "1 1 5 2\n0 0 1\n0 0 3\n",
    "3 3 3 1\n1 1 1\n",
    "1 1 1 0\n",
    "100000000 100000000 100000000 0\n",
    "100000000 100000000 100000000 3\n0 0 0\n1 0 0\n99999999 99999999 99999999\n",
    "2 2 2 7\n0 0 0\n0 0 1\n0 1 0\n0 1 1\n1 0 0\n1 0 1\n1 1 0\n",
    "1 3 3 4\n0 1 1\n0 0 1\n0 1 0\n0 2 2\n",
    "3 3 3 6\n1 1 0\n1 1 2\n1 0 1\n1 2 1\n0 1 1\n2 1 1\n",
    "1 100000000 1 2\n0 5 0\n0 7 0\n",
]


def _dim():
    return st.one_of(
        st.integers(1, 5),
        st.integers(1, 10**8),
        st.sampled_from([1, 2, 3, 10**8]),
    )


@st.composite
def _gen(draw):
    a = draw(_dim())
    b = draw(_dim())
    c = draw(_dim())
    total = a * b * c
    maxn = min(200, total - 1)
    cluster = draw(st.booleans()) or draw(st.booleans())
    if cluster:
        w = draw(st.integers(1, 6))
        x0 = draw(st.integers(0, a - 1))
        y0 = draw(st.integers(0, b - 1))
        z0 = draw(st.integers(0, c - 1))
        x1 = min(a - 1, x0 + w - 1)
        y1 = min(b - 1, y0 + w - 1)
        z1 = min(c - 1, z0 + w - 1)
        vol = (x1 - x0 + 1) * (y1 - y0 + 1) * (z1 - z0 + 1)
        ms = min(maxn, vol)
        pts = draw(st.lists(
            st.tuples(st.integers(x0, x1), st.integers(y0, y1), st.integers(z0, z1)),
            min_size=0, max_size=ms, unique=True))
    else:
        ms = min(maxn, 60)
        pts = draw(st.lists(
            st.tuples(st.integers(0, a - 1), st.integers(0, b - 1), st.integers(0, c - 1)),
            min_size=0, max_size=ms, unique=True))
    lines = ["%d %d %d %d" % (a, b, c, len(pts))]
    for x, y, z in pts:
        lines.append("%d %d %d" % (x, y, z))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
