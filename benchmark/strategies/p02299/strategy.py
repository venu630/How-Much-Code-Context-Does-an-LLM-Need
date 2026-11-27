import math
import string
import itertools
from hypothesis import strategies as st


def _orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def _on_seg(a, b, p):
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def _seg_inter(p1, p2, p3, p4):
    d1 = _orient(p3, p4, p1)
    d2 = _orient(p3, p4, p2)
    d3 = _orient(p1, p2, p3)
    d4 = _orient(p1, p2, p4)
    if d1 * d2 < 0 and d3 * d4 < 0:
        return True
    if d1 == 0 and _on_seg(p3, p4, p1):
        return True
    if d2 == 0 and _on_seg(p3, p4, p2):
        return True
    if d3 == 0 and _on_seg(p1, p2, p3):
        return True
    if d4 == 0 and _on_seg(p1, p2, p4):
        return True
    return False


def _valid_polygon(P):
    n = len(P)
    if n < 3:
        return False
    if len(set(P)) != n:
        return False
    area2 = 0
    for i in range(n):
        a = P[i]
        b = P[(i + 1) % n]
        area2 += a[0] * b[1] - a[1] * b[0]
    if area2 <= 0:
        return False
    for i in range(n):
        a = P[i]
        b = P[(i + 1) % n]
        c = P[(i + 2) % n]
        # adjacent edges: must not fold back on each other
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        dt = (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])
        if cr == 0 and dt < 0:
            return False
    for i in range(n):
        for j in range(i + 1, n):
            if j == i + 1 or (i == 0 and j == n - 1):
                continue
            if _seg_inter(P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]):
                return False
    return True


def _fmt(P, Qs):
    lines = [str(len(P))]
    lines += ["%d %d" % p for p in P]
    lines.append(str(len(Qs)))
    lines += ["%d %d" % q for q in Qs]
    return "\n".join(lines) + "\n"


def _parabola_example():
    P = [(i, 4 * i * i) for i in range(-49, 50)]
    P.append((0, 10000))
    Qs = [(0, 0), (0, 5000), (0, -1), (49, 9604), (-49, 9604), (0, 10000),
          (10, 400), (10, 401), (10, 399), (0, 9999), (-10000, 0), (25, 5000)]
    return _fmt(P, Qs)


EXAMPLES = [
    "4\n0 0\n3 1\n2 3\n0 3\n3\n2 1\n0 2\n3 2\n",
    "3\n0 0\n2 0\n0 2\n6\n1 1\n0 0\n1 0\n2 2\n0 1\n-1 0\n",
    "8\n0 0\n6 0\n6 4\n4 4\n4 2\n2 2\n2 4\n0 4\n10\n1 1\n3 3\n3 2\n5 4\n1 2\n3 0\n7 2\n-1 0\n5 3\n3 4\n",
    "4\n-10000 -10000\n10000 -10000\n10000 10000\n-10000 10000\n7\n-10000 -10000\n0 0\n10000 0\n0 10000\n10000 10000\n-9999 9999\n-10000 3\n",
    _parabola_example(),
    "6\n0 0\n4 0\n4 4\n2 1\n0 4\n0 2\n8\n2 1\n2 2\n2 0\n1 1\n3 1\n0 3\n4 2\n2 3\n",
    "5\n0 0\n2 0\n4 0\n4 2\n0 2\n6\n2 0\n1 0\n3 1\n5 0\n-1 0\n2 2\n",
]


@st.composite
def _polygon(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        # star-shaped polygon by angle
        n = draw(st.integers(3, 40))
        R = draw(st.sampled_from([3, 5, 10, 30, 100, 1000, 10000]))
        cmax = 10000 - R
        cx = draw(st.integers(-min(cmax, 5), min(cmax, 5))) if R > 9000 else draw(st.integers(-min(cmax, 50), min(cmax, 50)))
        cy = draw(st.integers(-min(cmax, 50), min(cmax, 50))) if R <= 9000 else draw(st.integers(-min(cmax, 5), min(cmax, 5)))
        off = draw(st.floats(0, 2 * math.pi))
        pts = []
        for i in range(n):
            jit = draw(st.floats(-0.4, 0.4))
            ang = off + 2 * math.pi * (i + jit) / n
            r = draw(st.integers(max(1, R // 4), R))
            x = cx + int(round(r * math.cos(ang)))
            y = cy + int(round(r * math.sin(ang)))
            x = max(-10000, min(10000, x))
            y = max(-10000, min(10000, y))
            pts.append((x, y))
        # dedupe consecutive / repeated
        P = []
        for p in pts:
            if p not in P:
                P.append(p)
    elif kind == 1:
        # rectilinear comb
        teeth = draw(st.integers(1, 10))
        w = draw(st.integers(1, 5))
        h = draw(st.integers(2, 8))
        base = draw(st.integers(1, 4))
        ox = draw(st.integers(-20, 20))
        oy = draw(st.integers(-20, 20))
        W = w * (2 * teeth - 1)
        P = [(ox, oy), (ox + W, oy)]
        # top going right to left
        for t in range(teeth - 1, -1, -1):
            x1 = ox + 2 * t * w + w
            x0 = ox + 2 * t * w
            P.append((x1, oy + base + h))
            P.append((x0, oy + base + h))
            if t > 0:
                P.append((x0, oy + base))
                P.append((x0 - w, oy + base))
        # fix: first top point must connect from (ox+W, oy)
        P = [p for i, p in enumerate(P) if p not in P[:i]]
    else:
        # small random convex hull-ish via star with tiny coords
        n = draw(st.integers(3, 8))
        pts = draw(st.lists(st.tuples(st.integers(-6, 6), st.integers(-6, 6)), min_size=n, max_size=n, unique=True))
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        P = sorted(pts, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    if not _valid_polygon(P):
        P = draw(st.sampled_from([
            [(0, 0), (3, 1), (2, 3), (0, 3)],
            [(0, 0), (6, 0), (6, 4), (4, 4), (4, 2), (2, 2), (2, 4), (0, 4)],
            [(0, 0), (4, 0), (4, 4), (2, 1), (0, 4), (0, 2)],
            [(-5, -5), (5, -5), (0, 7)],
        ]))
    return P


@st.composite
def _inputs(draw):
    P = draw(_polygon())
    n = len(P)
    xs = [p[0] for p in P]
    ys = [p[1] for p in P]
    lox, hix = max(-10000, min(xs) - 2), min(10000, max(xs) + 2)
    loy, hiy = max(-10000, min(ys) - 2), min(10000, max(ys) + 2)
    q = draw(st.integers(1, 60))
    Qs = []
    for _ in range(q):
        t = draw(st.integers(0, 9))
        if t == 0:
            Qs.append(P[draw(st.integers(0, n - 1))])
        elif t <= 3:
            i = draw(st.integers(0, n - 1))
            a = P[i]
            b = P[(i + 1) % n]
            dx, dy = b[0] - a[0], b[1] - a[1]
            g = math.gcd(abs(dx), abs(dy))
            k = draw(st.integers(0, g))
            Qs.append((a[0] + dx // g * k, a[1] + dy // g * k))
        elif t <= 8:
            Qs.append((draw(st.integers(lox, hix)), draw(st.integers(loy, hiy))))
        else:
            Qs.append((draw(st.integers(-10000, 10000)), draw(st.integers(-10000, 10000))))
    return _fmt(P, Qs)


def inputs():
    return _inputs()
