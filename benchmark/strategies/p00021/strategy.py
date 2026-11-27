# MASK_UNREACHABLE
from hypothesis import strategies as st
import math

EXAMPLES = [
    "2\n0.0 0.0 1.0 1.0 1.0 0.0 2.0 1.0\n3.0 2.0 9.0 6.0 13.0 5.0 7.0 9.0\n",
    "1\n0 0 0 0 0 0 0 0\n",
    "1\n-100.0 -100.0 100.0 100.0 -100.0 100.0 100.0 -100.0\n",
    "3\n0.00001 0.00002 0.00003 0.00004 1.0 1.0 1.00002 1.00002\n1.0 2.0 1.0 5.0 3.0 -7.0 3.0 9.0\n-5.5 2.0 5.5 2.0 -100 -100 100 -100\n",
    "1\n1.5 1.5 1.5 1.5 2.0 3.0 4.0 5.0\n",
    "2\n0.1 0.2 0.3 0.6 0.0 0.0 0.2 0.4\n99.99999 -99.99999 -99.99999 99.99999 12.34567 -76.54321 -12.34567 76.54321\n",
    "1\n3.0 2.0 9.0 6.0 13.0 5.0 7.0 9.0\n",
]


def _fmt(v, d):
    if d == 0:
        return str(v) if v % 2 == 0 else str(v) + ".0"
    return f"{v / 10 ** d:.{d}f}"


@st.composite
def _dataset(draw):
    d = draw(st.integers(0, 5))
    lim = 100 * 10 ** d
    small = draw(st.booleans())
    if small:
        rng = min(lim, 10 * 10 ** d) if d > 0 else 10
    else:
        rng = lim
    coord = st.integers(-rng, rng)
    kind = draw(st.sampled_from(["random", "parallel", "parallel", "degenerate"]))
    ax, ay, bx, by, cx, cy = [draw(coord) for _ in range(6)]
    dx_, dy_ = draw(coord), draw(coord)
    if kind == "parallel":
        vx, vy = bx - ax, by - ay
        g = math.gcd(vx, vy)
        if g > 0 and draw(st.booleans()):
            vx //= g
            vy //= g
        k = draw(st.sampled_from([-3, -2, -1, 1, 2, 3]))
        tx, ty = cx + k * vx, cy + k * vy
        if -lim <= tx <= lim and -lim <= ty <= lim:
            dx_, dy_ = tx, ty
        else:
            tx, ty = cx + vx, cy + vy
            if -lim <= tx <= lim and -lim <= ty <= lim:
                dx_, dy_ = tx, ty
    elif kind == "degenerate":
        which = draw(st.sampled_from(["ab", "cd", "both"]))
        if which in ("ab", "both"):
            bx, by = ax, ay
        if which in ("cd", "both"):
            dx_, dy_ = cx, cy
    vals = [ax, ay, bx, by, cx, cy, dx_, dy_]
    return " ".join(_fmt(v, d) for v in vals)


@st.composite
def _input(draw):
    n = draw(st.integers(1, 20))
    lines = [draw(_dataset()) for _ in range(n)]
    return f"{n}\n" + "\n".join(lines) + "\n"


def inputs():
    return _input()
