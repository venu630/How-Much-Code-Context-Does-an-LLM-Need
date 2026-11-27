import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """3
95 20 180 18
125 20 185 18
40 27 195 10
1
5 5 5 4
2
5 5 5 4
5 5 5 3
2
5 5 5 4
5 7 5 3
16
2338 3465 29034 710
1571 14389 25019 842
1706 8015 11324 1155
1899 4359 33815 888
2160 10364 20511 1264
2048 8835 23706 1906
2598 13041 23679 618
1613 11112 8003 1125
1777 4754 25986 929
2707 9945 11458 617
1153 10358 4305 755
2462 8450 21838 934
1822 11539 10025 1639
1473 11939 12924 638
1388 8519 18653 834
2239 7384 32729 862
0
"""

EXAMPLES = [
    SAMPLE,
    "1\n5 5 5 4\n0\n",
    "2\n100 100 100 50\n100 100 100 20\n0\n",
    "3\n2000 8000 18000 1000\n2000 8000 18000 500\n2010 8000 18003 200\n0\n",
    "2\n500 500 500 10\n505 500 500 100\n0\n",
    "3\n100 100 100 50\n150 100 120 40\n100 100 100 25\n0\n",
    "100\n" + "".join("2000 8000 18000 %d\n" % (10 * k) for k in range(1, 101)) + "0\n",
    "100\n" + "".join("2000 8000 %d %d\n" % (300 + 350 * i, 100 + (i % 50)) for i in range(100)) + "0\n",
    "1\n5 5 5 4\n2\n500 500 500 10\n505 500 500 100\n0\n",
]


def _in_bounds(s):
    x, y, z, r = s
    return 1 <= r <= 2000 and x - r > 0 and x + r < 4000 and y - r > 0 and y + r < 16000 and z - r > 0 and z + r < 36000


def _crit(a, b):
    xa, ya, za, ra = a
    xb, yb, zb, rb = b
    dd = (xa - xb) ** 2 + (ya - yb) ** 2 + (za - zb) ** 2
    if dd == (ra + rb) ** 2 or dd == (ra - rb) ** 2:
        return None
    if dd > (ra + rb) ** 2 or dd < (ra - rb) ** 2:
        return []
    d = math.sqrt(dd)
    al = (dd + ra * ra - rb * rb) / (2 * d)
    h = math.sqrt(max(0.0, ra * ra - al * al))
    uz = (zb - za) / d
    cz = za + al * uz
    s = h * math.sqrt(max(0.0, 1 - uz * uz))
    if s == 0:
        return [cz]
    return [cz - s, cz + s]


def _try_add(s, spheres, zvals):
    if not _in_bounds(s):
        return None
    new = [float(s[2] - s[3]), float(s[2] + s[3])]
    for t in spheres:
        c = _crit(s, t)
        if c is None:
            return None
        new.extend(c)
    comb = sorted(zvals + new)
    for i in range(len(comb) - 1):
        if comb[i + 1] - comb[i] < 0.02:
            return None
    return new


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(2, 20), st.integers(20, 40)))
    scale = draw(st.sampled_from([60, 200, 600, 2000, 36000]))
    sx, sy, sz = min(4000, scale), min(16000, scale), min(36000, scale)
    ox = draw(st.integers(0, 4000 - sx))
    oy = draw(st.integers(0, 16000 - sy))
    oz = draw(st.integers(0, 36000 - sz))
    rmax = max(1, min(2000, (min(sx, sy, sz) - 2) // 2, max(1, scale // 4)))
    spheres = []
    zvals = []
    for _ in range(n):
        for _att in range(4):
            mode = "gen"
            if spheres:
                mode = draw(st.sampled_from(["gen", "gen", "gen", "inside", "inside", "contains"]))
            if mode == "inside":
                p = spheres[draw(st.integers(0, len(spheres) - 1))]
                if p[3] < 2:
                    continue
                r = draw(st.integers(1, p[3] - 1))
                m = (p[3] - r - 1) // 2
                dx = draw(st.integers(-m, m))
                dy = draw(st.integers(-m, m))
                dz = draw(st.integers(-m, m))
                s = (p[0] + dx, p[1] + dy, p[2] + dz, r)
            elif mode == "contains":
                p = spheres[draw(st.integers(0, len(spheres) - 1))]
                k = draw(st.integers(1, 60))
                r = p[3] + k
                m = (k - 1) // 2
                dx = draw(st.integers(-m, m))
                dy = draw(st.integers(-m, m))
                dz = draw(st.integers(-m, m))
                s = (p[0] + dx, p[1] + dy, p[2] + dz, r)
            else:
                r = draw(st.integers(1, rmax))
                x = draw(st.integers(ox + r + 1, ox + sx - r - 1)) if sx - 2 * r - 2 >= 0 else ox + sx // 2
                y = draw(st.integers(oy + r + 1, oy + sy - r - 1)) if sy - 2 * r - 2 >= 0 else oy + sy // 2
                z = draw(st.integers(oz + r + 1, oz + sz - r - 1)) if sz - 2 * r - 2 >= 0 else oz + sz // 2
                s = (x, y, z, r)
            new = _try_add(s, spheres, zvals)
            if new is not None:
                spheres.append(s)
                zvals.extend(new)
                break
    if not spheres:
        spheres = [(5, 5, 5, 4)]
    lines = [str(len(spheres))] + ["%d %d %d %d" % s for s in spheres]
    return "\n".join(lines) + "\n"


@st.composite
def _full(draw):
    k = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(k)]
    return "".join(ds) + "0\n"


def inputs():
    return _full()
