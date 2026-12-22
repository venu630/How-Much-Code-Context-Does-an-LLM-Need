# MASK_UNREACHABLE
from hypothesis import strategies as st


def fmt(n, d):
    # n is a scaled integer (value = n / 10**d)
    if d == 0:
        return "%d.0" % n
    sign = "-" if n < 0 else ""
    a = abs(n)
    s = 10 ** d
    return "%s%d.%0*d" % (sign, a // s, d, a % s)


def _distinct(pts):
    return len(set(pts)) == 4


@st.composite
def dataset(draw):
    d = draw(st.integers(0, 5))
    S = 10 ** d
    lim = 100 * S
    mode = draw(st.sampled_from(["ortho", "ortho", "random", "parallel", "axis"]))
    coord = st.integers(-lim, lim)
    if mode == "random":
        pts = [(draw(coord), draw(coord)) for _ in range(4)]
    else:
        ax, ay = draw(coord), draw(coord)
        cx, cy = draw(coord), draw(coord)
        if mode == "axis":
            if draw(st.booleans()):
                dx, dy = draw(st.integers(1, 20)) * S, 0
            else:
                dx, dy = 0, draw(st.integers(1, 20)) * S
        else:
            dx = draw(st.integers(-20, 20))
            dy = draw(st.integers(-20, 20))
            if dx == 0 and dy == 0:
                dx = 1
            m = draw(st.sampled_from([1, S, max(1, S // 10)]))
            dx *= m
            dy *= m
        bx, by = ax + dx, ay + dy
        if mode == "parallel":
            ex, ey = dx, dy
        else:
            ex, ey = -dy, dx
        t = draw(st.sampled_from([1, -1, 2, -2]))
        ex2, ey2 = ex * t, ey * t
        dxp, dyp = cx + ex2, cy + ey2
        pts = [(ax, ay), (bx, by), (cx, cy), (dxp, dyp)]
        clamp = lambda v: max(-lim, min(lim, v))
        if any(abs(v) > lim for p in pts for v in p):
            # shift into range: recentre segments
            pts = [(ax, ay), (bx, by), (cx, cy), (dxp, dyp)]
            # fallback: rebuild at origin-ish
            ax, ay = 0, 0
            cx, cy = 0, 0
            bx, by = dx, dy
            dxp, dyp = ex2, ey2
            if any(abs(v) > lim for v in (bx, by, dxp, dyp)):
                bx, by = clamp(bx), clamp(by)
                dxp, dyp = clamp(dxp), clamp(dyp)
            cx, cy = -S if lim >= S else -1, S if lim >= S else 1
            dxp, dyp = clamp(cx + ex2), clamp(cy + ey2)
            pts = [(ax, ay), (bx, by), (cx, cy), (dxp, dyp)]
    if not _distinct(pts):
        pts = [(0, 0), (S, S), (0, -S), (S, -2 * S)]
    return " ".join(fmt(v, d) for p in pts for v in p)


def inputs():
    return st.lists(dataset(), min_size=1, max_size=100).map(lambda ls: "\n".join(ls) + "\n")


EXAMPLES = [
    "1.0 1.0 2.0 2.0 0.0 0.0 1.0 -1.0\n0.0 0.0 2.0 0.0 -1.0 2.0 2.0 2.0\n10.0 6.0 3.4 5.2 6.8 9.5 4.3 2.1\n2.5 3.5 2.5 4.5 -3.3 -2.3 6.8 -2.3\n",
    "0.0 0.0 1.0 0.0 0.0 0.0 0.0 1.0\n",
    "-100.0 -100.0 100.0 100.0 -100.0 100.0 100.0 -100.0\n",
    "0.00001 0.00001 0.00002 0.00002 -0.00001 0.00003 0.00001 0.00001\n",
    "1.5 2.5 3.5 4.5 0.0 0.0 1.0 1.0\n",
    "-99.99999 0.0 99.99999 0.0 0.0 -99.99999 0.0 99.99999\n100.0 100.0 -100.0 -100.0 0.0 1.0 1.0 0.0\n",
    "0.0 0.0 3.0 4.0 1.0 1.0 5.0 -2.0\n0.0 0.0 3.0 4.0 1.0 1.0 5.0 -2.00001\n",
    "".join("%d.0 0.0 %d.0 1.0 -5.0 %d.0 5.0 %d.0\n" % (i, i, i, i) for i in range(-50, 50)),
]
