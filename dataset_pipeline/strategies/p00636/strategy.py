import math
import string
import itertools
from hypothesis import strategies as st

_EPS = 1e-8
_PP0 = [0j, 4 + 0j, 4 + 4j, 4j]


def _EQ(a, b):
    return abs(a - b) < _EPS


def _dcmp(x):
    if _EQ(x, 0):
        return 0
    return -1 if x <= 0 else 1


def _cross(a, b):
    return a.real * b.imag - a.imag * b.real


def _cp(seg, bs, be):
    a1 = _cross(be - bs, seg[0] - bs)
    a2 = _cross(be - bs, seg[1] - bs)
    return complex((seg[0].real * a2 - seg[1].real * a1) / (a2 - a1),
                   (seg[0].imag * a2 - seg[1].imag * a1) / (a2 - a1))


def _bis(a, b):
    ax, ay = (a.real + b.real) / 2, (a.imag + b.imag) / 2
    if _EQ(a.imag, b.imag):
        return [complex(ax, ay), complex(ax, ay + (b.real - a.real) * 100)]
    t = ax - (b.imag - a.imag) * 100
    return [complex(ax, ay), complex(t, (ax - t) * (b.real - a.real) / (b.imag - a.imag) + ay)]


def _cut(seg, p):
    ans, n = [], len(p)
    for i in range(n):
        d1 = _dcmp(_cross(seg[1] - seg[0], p[i] - seg[0]))
        t = p[0] if i + 1 == n else p[i + 1]
        d2 = _dcmp(_cross(seg[1] - seg[0], t - seg[0]))
        if d1 >= 0:
            ans.append(p[i])
        if d1 * d2 < 0:
            ans.append(_cp(seg, p[i], t))
    return ans


def _size(pts):
    n = len(pts)
    if n <= 1:
        return 0
    sz = 0
    for i in range(n):
        po = _PP0[0:]
        for j in range(n):
            if j == i:
                continue
            po = _cut(_bis(pts[i], pts[j]), po)
        w = len(po)
        if w >= 2:
            sz += w
    return sz


def _trim(strs):
    pts = [complex(float(a), float(b)) for a, b in strs]
    for k in range(len(strs), 1, -1):
        try:
            if _size(pts[:k]) <= 50:
                return strs[:k]
        except ZeroDivisionError:
            continue
    return strs[:1]


def _fmt(datasets):
    out = []
    for ds in datasets:
        out.append(str(len(ds)))
        for a, b in ds:
            out.append(a + " " + b)
    out.append("0")
    return "\n".join(out) + "\n"


EXAMPLES = [
    "2\n1 1\n3 3\n4\n1.0 0.5\n1.0 2.5\n3.0 1.5\n3.0 3.5\n1\n2.0 2.0\n0\n",
    "2\n2.0 1.0\n2.0 3.0\n0\n",
    "2\n1.0 2.0\n3.0 2.0\n0\n",
    "4\n1 1\n1 3\n3 1\n3 3\n0\n",
    "9\n0.5 0.5\n2 0.5\n3.5 0.5\n0.5 2\n2 2\n3.5 2\n0.5 3.5\n2 3.5\n3.5 3.5\n0\n",
    "3\n0 0\n2 2\n4 4\n0\n",
    "3\n2.0 2.0\n2.0 2.0\n1.0 3.0\n0\n",
    "1\n0 0\n2\n0 0\n4 4\n2\n0.0 4.0\n4.0 0.0\n0\n",
    "5\n0.3 3.7\n1.2 0.4\n2.5 2.5\n3.9 1.1\n3.0 3.9\n0\n",
]


@st.composite
def _coord(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        return str(draw(st.integers(0, 4)))
    if mode == 1:
        return "%.1f" % (draw(st.integers(0, 8)) / 2)
    if mode == 2:
        return "%.1f" % (draw(st.integers(0, 40)) / 10)
    return "%.3f" % (draw(st.integers(0, 4000)) / 1000)


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 3), st.integers(2, 8), st.integers(2, 14)))
    pts = [(draw(_coord()), draw(_coord())) for _ in range(n)]
    if n >= 2 and draw(st.integers(0, 5)) == 0:
        pts[1] = pts[0]
    return _trim(pts)


@st.composite
def _all(draw):
    k = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(k)]
    return _fmt(ds)


def inputs():
    return _all()
