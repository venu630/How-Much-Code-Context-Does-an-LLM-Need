import math
import string
import itertools
from hypothesis import strategies as st

LIM = 500
L_MAX = 10 ** 16


def _in_bounds(p):
    return all(-LIM <= v <= LIM for v in p)


def _outside_all(p, spheres):
    for (x, y, z, r, l) in spheres:
        dx, dy, dz = p[0] - x, p[1] - y, p[2] - z
        if dx * dx + dy * dy + dz * dz <= r * r:
            return False
    return True


def _valid_point(p, spheres):
    return _in_bounds(p) and _outside_all(p, spheres)


def _fallback_points(spheres):
    pts = []
    for x in range(-500, 501, 100):
        for y in range(-500, 501, 100):
            for z in range(-500, 501, 100):
                p = (x, y, z)
                if _outside_all(p, spheres):
                    pts.append(p)
                    if len(pts) >= 2:
                        return pts
    return pts


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    n_target = draw(st.integers(0, 50)) if big else draw(st.integers(0, 10))
    max_r = draw(st.sampled_from([5, 20, 60, 150]))
    spheres = []
    coord = st.integers(-LIM, LIM)
    for _ in range(n_target):
        c = (draw(coord), draw(coord), draw(coord))
        r = draw(st.integers(1, max_r))
        l = draw(st.one_of(st.integers(1, 100), st.integers(1, L_MAX), st.just(L_MAX)))
        ok = True
        for (x, y, z, rr, _) in spheres:
            d2 = (c[0] - x) ** 2 + (c[1] - y) ** 2 + (c[2] - z) ** 2
            if d2 <= (r + rr) ** 2:
                ok = False
                break
        if ok:
            spheres.append((c[0], c[1], c[2], r, l))

    fb = _fallback_points(spheres)
    if len(fb) < 2:
        spheres = []
        fb = [(0, 0, 0), (1, 1, 1)]

    q = draw(st.integers(1, 50)) if draw(st.booleans()) else draw(st.integers(1, 8))
    queries = []
    for qi in range(q):
        mode = draw(st.integers(0, 3)) if spheres else 0
        got = None
        if mode >= 1:
            i = draw(st.integers(0, len(spheres) - 1))
            x, y, z, r, _ = spheres[i]
            m = r + 30
            v = (draw(st.integers(-m, m)), draw(st.integers(-m, m)), draw(st.integers(-m, m)))
            if v[0] * v[0] + v[1] * v[1] + v[2] * v[2] > r * r:
                k = draw(st.integers(1, 3))
                s = (x + v[0], y + v[1], z + v[2])
                d = (x - k * v[0], y - k * v[1], z - k * v[2])
                if mode == 3:
                    # slightly offset to near-miss / graze
                    off = (draw(st.integers(-3, 3)), draw(st.integers(-3, 3)), draw(st.integers(-3, 3)))
                    d = (d[0] + off[0], d[1] + off[1], d[2] + off[2])
                if s != d and _valid_point(s, spheres) and _valid_point(d, spheres):
                    got = (s, d)
        if got is None:
            for _ in range(3):
                s = (draw(coord), draw(coord), draw(coord))
                d = (draw(coord), draw(coord), draw(coord))
                if s != d and _valid_point(s, spheres) and _valid_point(d, spheres):
                    got = (s, d)
                    break
        if got is None:
            got = (fb[0], fb[1]) if qi % 2 == 0 else (fb[1], fb[0])
        queries.append(got)

    lines = ["%d %d" % (len(spheres), len(queries))]
    for (x, y, z, r, l) in spheres:
        lines.append("%d %d %d %d %d" % (x, y, z, r, l))
    for (s, d) in queries:
        lines.append("%d %d %d %d %d %d" % (s[0], s[1], s[2], d[0], d[1], d[2]))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


_line50 = "50 3\n" + "".join(
    "%d 0 0 5 %d\n" % (-490 + 20 * i, i + 1) for i in range(50)
) + "-500 0 0 500 0 0\n0 100 0 0 -100 0\n500 0 0 -500 0 0\n"

EXAMPLES = [
    "5 1\n0 10 0 5 2\n0 20 0 5 12\n0 30 0 5 22\n0 40 0 5 32\n0 50 0 5 42\n0 0 0 0 60 0\n",
    "1 1\n10 5 0 5 9\n0 0 0 9 12 0\n",
    "5 5\n-38 -71 -293 75 1\n-158 -38 -405 66 1\n-236 -303 157 266 1\n316 26 411 190 1\n207 -312 -27 196 1\n-50 292 -375 -401 389 -389\n460 278 409 -329 -303 411\n215 -220 -200 309 -474 300\n261 -494 -87 -300 123 -463\n386 378 486 -443 -64 299\n",
    "0 1\n1 2 3 4 5 6\n",
    "3 4\n-200 0 0 50 10000000000000000\n0 0 0 50 10000000000000000\n200 0 0 50 10000000000000000\n-500 0 0 500 0 0\n500 0 0 -500 0 0\n-500 0 0 -100 0 0\n-500 -500 -500 500 500 500\n",
    "1 2\n0 0 0 10 7\n-20 10 0 20 10 0\n-20 11 0 20 11 0\n",
    "1 1\n0 0 0 1 1\n0 0 2 0 0 -2\n",
    _line50,
]
