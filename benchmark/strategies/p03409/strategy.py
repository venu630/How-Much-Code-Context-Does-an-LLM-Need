import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, reds, blues):
    lines = [str(n)]
    for a, b in reds:
        lines.append("%d %d" % (a, b))
    for c, d in blues:
        lines.append("%d %d" % (c, d))
    return "\n".join(lines) + "\n"


def _perm_case(n, ax, bx, ay, by):
    m = 2 * n
    xs = [(k * ax + bx) % m for k in range(m)]
    ys = [(k * ay + by) % m for k in range(m)]
    pts = list(zip(xs, ys))
    return _fmt(n, pts[:n], pts[n:])


EXAMPLES = [
    "3\n2 0\n3 1\n1 3\n4 2\n0 4\n5 5\n",
    "3\n0 0\n1 1\n5 2\n2 3\n3 4\n4 5\n",
    "2\n2 2\n3 3\n0 0\n1 1\n",
    "5\n0 0\n7 3\n2 2\n4 8\n1 6\n8 5\n6 9\n5 4\n9 1\n3 7\n",
    "5\n0 0\n1 1\n5 5\n6 6\n7 7\n2 2\n3 3\n4 4\n8 8\n9 9\n",
    "1\n0 0\n1 1\n",
    "1\n1 0\n0 1\n",
    _perm_case(30, 7, 3, 13, 5),
    _perm_case(100, 37, 0, 73, 11),
    _perm_case(50, 3, 1, 7, 2),
]


def _ranks(keys):
    order = sorted(range(len(keys)), key=lambda i: (keys[i], i))
    r = [0] * len(keys)
    for pos, i in enumerate(order):
        r[i] = pos
    return r


@st.composite
def _case(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=6),
        st.integers(min_value=3, max_value=40),
        st.integers(min_value=1, max_value=100),
    ))
    m = 2 * n
    K = draw(st.integers(min_value=1, max_value=4 * m))
    shift_x = draw(st.integers(min_value=0, max_value=K))
    shift_y = draw(st.integers(min_value=0, max_value=K))
    kx = draw(st.lists(st.integers(min_value=0, max_value=K), min_size=m, max_size=m))
    ky = draw(st.lists(st.integers(min_value=0, max_value=K), min_size=m, max_size=m))
    kx = [v + (shift_x if i >= n else 0) for i, v in enumerate(kx)]
    ky = [v + (shift_y if i >= n else 0) for i, v in enumerate(ky)]
    xs = _ranks(kx)
    ys = _ranks(ky)
    pts = list(zip(xs, ys))
    reds = pts[:n]
    blues = pts[n:]
    # shuffle orders within each colour
    rp = draw(st.permutations(list(range(n))))
    bp = draw(st.permutations(list(range(n))))
    reds = [reds[i] for i in rp]
    blues = [blues[i] for i in bp]
    return _fmt(n, reds, blues)


def inputs():
    return _case()
