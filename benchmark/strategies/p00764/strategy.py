import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(datasets):
    out = []
    for ds in datasets:
        out.append(str(len(ds)))
        for (x, y, r) in ds:
            out.append("%d %d %d" % (x, y, r))
    out.append("0")
    return "\n".join(out) + "\n"


_SAMPLE = """10
802 0 10
814 0 4
820 1 4
826 1 4
832 3 5
838 5 5
845 7 3
849 10 3
853 14 4
857 18 3
3
0 0 5
8 0 5
8 8 5
3
0 0 5
7 3 6
16 0 5
9
0 3 5
8 0 8
19 2 8
23 14 6
23 21 6
23 28 6
19 40 8
8 42 8
0 39 5
11
0 0 5
8 0 5
18 8 10
8 16 5
0 16 5
0 24 5
3 32 5
10 32 5
17 28 8
27 25 3
30 18 5
0
"""

EXAMPLES = [
    _SAMPLE,
    "3\n0 0 5\n8 0 5\n16 0 5\n0\n",
    "3\n0 0 5\n8 0 5\n8 8 5\n0\n",
    "3\n0 0 1\n2 1 2\n5 0 2\n0\n",
    _fmt([[(10 * i, 3 * (i % 2), 6) for i in range(100)]]),
    _fmt([[(10 * i, 6 * (i % 2), 6) for i in range(100)]]),
    _fmt([[(30 * i, 10 * (i % 2), 25) for i in range(30)],
          [(1000 - 10 * i, 1000 - 6 * (i % 2), 6) for i in range(5)]]),
    "4\n0 0 5\n8 0 5\n8 8 5\n0 8 5\n3\n0 0 5\n7 3 6\n16 0 5\n0\n",
]


def _valid_next(circles, nx, ny, r2):
    if not (0 <= nx <= 1000 and 0 <= ny <= 1000):
        return False
    x1, y1, r1 = circles[-1]
    d2 = (nx - x1) ** 2 + (ny - y1) ** 2
    lo = max(r1, r2)
    hi = r1 + r2
    if not (d2 > lo * lo and d2 < hi * hi):
        return False
    for (xj, yj, rj) in circles[:-1]:
        dd = (nx - xj) ** 2 + (ny - yj) ** 2
        if dd <= (rj + r2) ** 2:
            return False
    return True


@st.composite
def _chain(draw):
    n_target = draw(st.one_of(st.integers(3, 8), st.integers(3, 100)))
    x0 = draw(st.integers(300, 700))
    y0 = draw(st.integers(300, 700))
    r0 = draw(st.integers(1, 25))
    circles = [(x0, y0, r0)]
    heading = draw(st.integers(0, 359))
    turn_max = draw(st.sampled_from([0, 10, 30, 60, 90, 120]))
    rad_mode = draw(st.sampled_from(["any", "small", "big", "fixed"]))
    fixed_r = draw(st.integers(1, 25))
    while len(circles) < n_target:
        ok = False
        for _ in range(6):
            if rad_mode == "any":
                r2 = draw(st.integers(1, 25))
            elif rad_mode == "small":
                r2 = draw(st.integers(1, 6))
            elif rad_mode == "big":
                r2 = draw(st.integers(15, 25))
            else:
                r2 = fixed_r
            turn = draw(st.integers(-turn_max, turn_max))
            t = draw(st.integers(1, 99))
            x1, y1, r1 = circles[-1]
            lo = max(r1, r2)
            hi = r1 + r2
            d = lo + (hi - lo) * t / 100.0
            ang = math.radians(heading + turn)
            nx = int(round(x1 + d * math.cos(ang)))
            ny = int(round(y1 + d * math.sin(ang)))
            if _valid_next(circles, nx, ny, r2):
                circles.append((nx, ny, r2))
                heading += turn
                ok = True
                break
        if not ok:
            break
    if len(circles) < 2:
        circles.append((x0 + r0, y0 + 1, r0))
    if len(circles) < 3:
        (ax, ay, ar), (bx, by, br) = circles[0], circles[1]
        circles.append((2 * bx - ax, 2 * by - ay, ar))
    return circles


@st.composite
def _input(draw):
    k = draw(st.integers(1, 3))
    datasets = [draw(_chain()) for _ in range(k)]
    return _fmt(datasets)


def inputs():
    return _input()
