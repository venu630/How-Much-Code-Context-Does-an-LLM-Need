# MASK_UNREACHABLE
from hypothesis import strategies as st


def _det(a, b, c):
    return (a[0] * b[1] * c[2] + a[2] * b[0] * c[1] + a[1] * b[2] * c[0]
            - a[2] * b[1] * c[0] - a[1] * b[0] * c[2] - a[0] * b[2] * c[1])


def _sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def _fmt(pts):
    return "".join("%d %d %d\n" % tuple(p) for p in pts)


EXAMPLES = [
    "-10 0 0\n10 0 0\n0 10 0\n0 10 10\n0 0 10\n",
    "-10 6 6\n10 6 6\n0 10 0\n0 10 10\n0 0 10\n",
    "-100 -100 -100\n100 100 100\n0 0 100\n100 0 0\n0 100 0\n",
    "0 0 0\n0 0 1\n-1 -1 5\n1 -1 5\n0 2 5\n",
    "0 0 0\n0 0 10\n-1 -1 5\n1 -1 5\n0 2 5\n",
    "0 0 0\n0 0 10\n0 0 5\n5 0 5\n0 5 5\n",
    "0 0 0\n0 0 5\n-1 -1 5\n1 -1 5\n0 2 5\n",
    "100 100 100\n-100 -100 -100\n-100 100 -100\n100 -100 -100\n-100 -100 100\n",
]


@st.composite
def _gen(draw):
    r = draw(st.sampled_from([3, 10, 30, 100]))
    coord = st.integers(-r, r)
    pt = st.tuples(coord, coord, coord)
    while True:
        p0 = draw(pt)
        p1 = draw(pt)
        if p0 == p1:
            continue
        mode = draw(st.integers(0, 2))
        if mode == 0:
            A, B, C = draw(pt), draw(pt), draw(pt)
        else:
            # triangle near the midpoint of segment, to get more MISS cases
            m = tuple((p0[i] + p1[i]) // 2 for i in range(3))
            off = st.integers(-r, r)
            pts = []
            for _ in range(3):
                q = tuple(max(-100, min(100, m[i] + draw(off))) for i in range(3))
                pts.append(q)
            A, B, C = pts
        if _det(_sub(A, p0), _sub(B, p0), _sub(C, p0)) == 0:
            continue
        return _fmt([p0, p1, A, B, C])


def inputs():
    return _gen()
