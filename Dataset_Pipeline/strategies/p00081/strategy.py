# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(k, d):
    if d == 0:
        return "%d.0" % k if False else str(k)
    v = k / (10 ** d)
    return "{:.{}f}".format(v, d)


def _valid(vals):
    x1, y1, x2, y2, xq, yq = vals
    if x1 == x2 and y1 == y2:
        return False
    cr = (x2 - x1) * (yq - y1) - (y2 - y1) * (xq - x1)
    return cr != 0


@st.composite
def _line(draw):
    d = draw(st.integers(0, 3))
    lim = 100 * 10 ** d
    mode = draw(st.integers(0, 3))
    if mode == 0:
        c = st.integers(-lim, lim)
    elif mode == 1:
        c = st.sampled_from([-lim, lim, 0, 1, -1])
    elif mode == 2:
        c = st.integers(-10, 10)
    else:
        c = st.integers(-lim, lim)
    vals = draw(st.lists(c, min_size=6, max_size=6).filter(_valid))
    return ",".join(_fmt(v, d) for v in vals)


@st.composite
def _input(draw):
    n = draw(st.integers(1, 50))
    lines = draw(st.lists(_line(), min_size=n, max_size=n))
    return "\n".join(lines) + "\n"


def inputs():
    return _input()


EXAMPLES = [
    "1.0,0.0,-1.0,0.0,1.0,1.0\n1.0,0.0,0.0,-1.0,3.0,0.0\n0.0,1.0,0.0,-1.0,1.0,1.0\n",
    "0.0,0.0,1.0,1.0,1.0,0.0\n",
    "-100.0,-100.0,100.0,100.0,100.0,-100.0\n",
    "100.0,100.0,-100.0,100.0,-100.0,-100.0\n",
    "0.001,0.002,-0.003,0.004,0.005,-0.006\n",
    "12.345,-67.891,23.456,78.912,-99.999,0.001\n0,0,0,5,3,3\n",
    "-100.0,0.0,100.0,0.0,0.0,100.0\n-100.0,0.0,100.0,0.0,0.0,-100.0\n0.0,-100.0,0.0,100.0,-100.0,0.0\n",
    "".join("{:.1f},{:.1f},{:.1f},{:.1f},{:.1f},{:.1f}\n".format(i, -i, i + 1, i + 2, -i - 3, i) for i in range(-25, 25)),
]
