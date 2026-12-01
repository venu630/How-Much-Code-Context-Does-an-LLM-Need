import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, keys):
    lines = ["%d %d" % (n, len(keys))]
    for a, boxes in keys:
        lines.append("%d %d" % (a, len(boxes)))
        lines.append(" ".join(str(x) for x in boxes))
    return "\n".join(lines) + "\n"


def _mask_to_boxes(mask, n):
    return [j + 1 for j in range(n) if (mask >> j) & 1]


def _big_example(n, m, mult, shift):
    keys = []
    full = (1 << n) - 1
    for i in range(m):
        a = (i * mult + shift) % 100000 + 1
        mask = ((i * 37 + shift) % full) + 1
        keys.append((a, _mask_to_boxes(mask, n)))
    return _fmt(n, keys)


EXAMPLES = [
    "2 3\n10 1\n1\n15 1\n2\n30 2\n1 2\n",
    "12 1\n100000 1\n2\n",
    "4 6\n67786 3\n1 3 4\n3497 1\n2\n44908 3\n2 3 4\n2156 3\n2 3 4\n26230 1\n2\n86918 1\n3\n",
    "1 1\n1 1\n1\n",
    "12 1\n100000 12\n1 2 3 4 5 6 7 8 9 10 11 12\n",
    "3 2\n5 1\n1\n5 1\n2\n",
    "3 4\n7 3\n1 2 3\n7 3\n1 2 3\n3 1\n1\n3 2\n2 3\n",
    _big_example(12, 120, 7919, 3),
    _big_example(12, 100, 104729, 11),
]


@st.composite
def _key(draw, n, avoid):
    # avoid: a box index (1-based) that must not be included, or 0
    allowed = [j for j in range(1, n + 1) if j != avoid]
    if not allowed:
        allowed = list(range(1, n + 1))
    kind = draw(st.integers(0, 4))
    if kind == 0:
        boxes = [draw(st.sampled_from(allowed))]
    elif kind == 1:
        boxes = allowed[:]
    else:
        boxes = draw(st.lists(st.sampled_from(allowed), min_size=1,
                              max_size=len(allowed), unique=True))
    boxes = sorted(set(boxes))
    a = draw(st.one_of(st.integers(1, 10), st.integers(1, 100000),
                       st.just(100000)))
    return (a, boxes)


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 12))
    if n >= 12:
        maxm = 120
    elif n >= 10:
        maxm = 200
    else:
        maxm = 200
    m = draw(st.one_of(st.integers(1, 10), st.integers(1, maxm)))
    avoid = 0
    if n >= 2 and draw(st.integers(0, 2)) == 0:
        avoid = draw(st.integers(1, n))
    keys = [draw(_key(n, avoid)) for _ in range(m)]
    return _fmt(n, keys)


def inputs():
    return _inputs()
