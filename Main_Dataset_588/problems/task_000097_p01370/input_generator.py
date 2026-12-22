import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(datasets):
    lines = []
    for t, obs, s in datasets:
        lines.append("%d %d" % (t, len(obs)))
        for x, y in obs:
            lines.append("%d %d" % (x, y))
        lines.append("%d %d" % s)
    lines.append("0 0")
    return "\n".join(lines) + "\n"


SAMPLE = """1 1
1 0
0 0
2 2
-2 1
2 0
2 2
2 0
-1 1
4 4
-2 1
1 -2
1 2
3 -3
-2 0
4 6
0 1
1 1
1 0
-1 0
-1 -1
0 -1
0 0
0 0
"""

EXAMPLES = [
    SAMPLE,
    "1 0\n0 0\n0 0\n",
    "30 0\n0 0\n0 0\n",
    "30 0\n30 30\n30 0\n-30 -30\n0 0\n",
    _fmt([(30, [(x, y) for x in range(-30, 31, 4) for y in range(-30, 31, 4) if (x, y) != (0, 0)][:300], (0, 0))]),
    _fmt([(30, [(x, y) for x in range(-10, 11) for y in range(-10, 11) if (x, y) != (1, 1)][:300], (1, 1))]),
    _fmt([(5, [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1)], (0, 0)),
          (1, [(0, 1), (0, -1), (1, 0)], (0, 0)),
          (2, [], (-30, 30))]),
    _fmt([(30, [(x, 0) for x in range(-30, 31) if x != 0] + [(0, y) for y in range(-30, 31) if y != 0], (5, 5))]),
]


@st.composite
def _dataset(draw):
    t = draw(st.one_of(st.integers(1, 30), st.sampled_from([1, 2, 30])))
    r = draw(st.sampled_from([1, 2, 3, 5, 10, 30]))
    cap = min(300, (2 * r + 1) ** 2)
    coord = st.integers(-r, r)
    obs = draw(st.lists(st.tuples(coord, coord), max_size=cap, unique=True))
    sx = draw(st.integers(-min(r, 30), min(r, 30)))
    sy = draw(st.integers(-min(r, 30), min(r, 30)))
    if draw(st.booleans()):
        sx = draw(st.integers(-30, 30))
        sy = draw(st.integers(-30, 30))
    s = (sx, sy)
    obs = [p for p in obs if p != s]
    return (t, obs, s)


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 4))
    ds = [draw(_dataset()) for _ in range(k)]
    return _fmt(ds)


def inputs():
    return _inputs()
