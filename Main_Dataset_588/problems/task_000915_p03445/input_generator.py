import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n1\n1 1\n",
    "2 3\n1\n1 2\n",
    "3 3\n1\n1 1\n",
    "4 4\n4\n0 1\n1 1\n2 1\n2 2\n",
    "1000000 1000000\n1\n0 0\n",
    "1 2\n1\n0 0\n",
    "1000000 1000000\n5\n0 0\n999999 999999\n500000 3\n2 500000\n777 777\n",
    "10 1\n1\n9 0\n",
    "7 9\n4\n1 1\n3 3\n5 5\n1 7\n",
    "1000000 3\n3\n0 1\n2 1\n999999 0\n",
]


def _compress(n, coords):
    segs = []
    pre = -1
    for i in sorted(set(coords)) + [n]:
        if i > pre + 1:
            segs.append(None)  # gap of white lines
        if i != n:
            segs.append(i)
        pre = i
    return segs


def _connected(h, w, black):
    if h * w - len(black) < 1:
        return False
    rs = _compress(h, [x for x, _ in black])
    cs = _compress(w, [y for _, y in black])
    R, C = len(rs), len(cs)

    def white(a, b):
        if rs[a] is None or cs[b] is None:
            return True
        return (rs[a], cs[b]) not in black

    cells = [(a, b) for a in range(R) for b in range(C) if white(a, b)]
    if not cells:
        return False
    seen = {cells[0]}
    stack = [cells[0]]
    while stack:
        a, b = stack.pop()
        for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            na, nb = a + da, b + db
            if 0 <= na < R and 0 <= nb < C and (na, nb) not in seen and white(na, nb):
                seen.add((na, nb))
                stack.append((na, nb))
    return len(seen) == len(cells)


def _dim():
    return st.one_of(
        st.integers(1, 6),
        st.integers(1, 30),
        st.integers(1, 10**6),
        st.sampled_from([1, 2, 3, 10**6, 10**6 - 1]),
    )


def _coord(n):
    return st.one_of(
        st.integers(0, n - 1),
        st.sampled_from(sorted({0, n - 1, min(1, n - 1), max(0, n - 2), n // 2})),
    )


@st.composite
def _gen(draw):
    h = draw(_dim())
    w = draw(_dim())
    if h * w < 2:
        if draw(st.booleans()):
            h = 2
        else:
            w = 2
    target = draw(st.integers(1, 6))
    black = set()
    attempts = draw(st.integers(target, target * 3))
    for _ in range(attempts):
        if len(black) >= target:
            break
        x = draw(_coord(h))
        y = draw(_coord(w))
        if (x, y) in black:
            continue
        nb = black | {(x, y)}
        if _connected(h, w, nb):
            black = nb
    if not black:
        black = {(0, 0)}
    bl = list(black)
    order = draw(st.permutations(bl))
    lines = ["%d %d" % (h, w), str(len(order))]
    for x, y in order:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
