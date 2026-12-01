# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4\n0 0\n3 1\n2 3\n0 3\n",
    "5\n0 0\n2 0\n1 1\n2 2\n0 2\n",
    "3\n0 0\n1 0\n0 1\n",
    "3\n-10000 -10000\n10000 -10000\n-10000 10000\n",
    "5\n0 0\n2 0\n4 0\n4 4\n0 4\n",
    "6\n0 0\n4 0\n4 4\n2 1\n0 4\n-1 2\n",
    "4\n-10000 -10000\n10000 -10000\n10000 10000\n-10000 10000\n",
    "8\n0 0\n1 0\n2 0\n2 1\n2 2\n1 2\n0 2\n0 1\n",
]


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join("%d %d\n" % p for p in pts)


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


@st.composite
def _star(draw):
    R = draw(st.sampled_from([3, 5, 10, 50, 1000, 10000]))
    n = draw(st.integers(3, 96))
    offs = draw(st.lists(st.tuples(st.integers(-R, R), st.integers(-R, R)),
                         min_size=n, max_size=n))
    seen = {}
    for dx, dy in offs:
        if dx == 0 and dy == 0:
            continue
        g = math.gcd(abs(dx), abs(dy))
        key = (dx // g, dy // g)
        if key not in seen:
            seen[key] = (dx, dy)

    def ok(d):
        if len(d) < 3:
            return False
        angs = sorted(math.atan2(v[1], v[0]) for v in d.values())
        gaps = [angs[i + 1] - angs[i] for i in range(len(angs) - 1)]
        gaps.append(angs[0] + 2 * math.pi - angs[-1])
        return max(gaps) < math.pi - 1e-9

    if not ok(seen):
        for v in [(R, 0), (0, R), (-R, 0), (0, -R)]:
            g = math.gcd(abs(v[0]), abs(v[1]))
            key = (v[0] // g, v[1] // g)
            if key not in seen:
                seen[key] = v
    vecs = sorted(seen.values(), key=lambda v: math.atan2(v[1], v[0]))
    cx = draw(st.integers(-10000 + R, 10000 - R))
    cy = draw(st.integers(-10000 + R, 10000 - R))
    pts = [(cx + dx, cy + dy) for dx, dy in vecs]
    k = draw(st.integers(0, len(pts) - 1))
    pts = pts[k:] + pts[:k]
    return _fmt(pts)


@st.composite
def _convex(draw):
    R = draw(st.sampled_from([2, 5, 20, 1000, 10000]))
    n = draw(st.integers(3, 100))
    pts = draw(st.lists(st.tuples(st.integers(-R, R), st.integers(-R, R)),
                        min_size=n, max_size=n))
    h = _hull(pts)
    if len(h) < 3:
        h = [(-R, -R), (R, -R), (0, R)]
    if draw(st.booleans()):
        out = []
        for i in range(len(h)):
            a = h[i]
            b = h[(i + 1) % len(h)]
            out.append(a)
            if len(out) < 99 and (a[0] + b[0]) % 2 == 0 and (a[1] + b[1]) % 2 == 0 and draw(st.booleans()):
                out.append(((a[0] + b[0]) // 2, (a[1] + b[1]) // 2))
        h = out
    h = h[:100]
    if len(h) < 3:
        h = [(-R, -R), (R, -R), (0, R)]
    k = draw(st.integers(0, len(h) - 1))
    h = h[k:] + h[:k]
    return _fmt(h)


def inputs():
    return st.one_of(_star(), _convex(), st.sampled_from(EXAMPLES))
