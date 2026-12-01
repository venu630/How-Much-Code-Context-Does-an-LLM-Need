import math
import string
import itertools
from hypothesis import strategies as st


def _shapes():
    bases = [
        [(0, 0), (1, 0), (2, 0), (3, 0)],  # I
        [(0, 0), (1, 0), (0, 1), (1, 1)],  # O
        [(0, 0), (1, 0), (2, 0), (1, 1)],  # T
        [(0, 0), (1, 0), (1, 1), (2, 1)],  # S/Z
        [(1, 0), (2, 0), (0, 1), (1, 1)],
        [(0, 0), (1, 0), (2, 0), (0, 1)],  # L/J
        [(0, 0), (1, 0), (2, 0), (2, 1)],
    ]
    res = []
    seen = set()
    for b in bases:
        cur = b
        for _ in range(4):
            mx = min(x for x, y in cur)
            my = min(y for x, y in cur)
            norm = tuple(sorted((x - mx, y - my) for x, y in cur))
            if norm not in seen:
                seen.add(norm)
                res.append(list(norm))
            cur = [(y, -x) for x, y in cur]
    return res


def _render(w, h, grid):
    lines = ["%d %d" % (w, h)]
    for y in range(h - 1, -1, -1):
        lines.append("".join(grid.get((x, y), (None, "."))[1] for x in range(w)))
    return "\n".join(lines) + "\n"


@st.composite
def _dataset(draw):
    shapes = _shapes()
    w = draw(st.integers(1, 10))
    fit = [s for s in shapes if max(x for x, y in s) < w]
    grid = {}  # (x,y) -> (pid, digit)
    top = [0] * w
    npieces = 0
    attempts = draw(st.integers(1, 30))
    for _ in range(attempts + 1):
        s = draw(st.sampled_from(fit))
        sw = max(x for x, y in s) + 1
        x0 = draw(st.integers(0, w - sw))
        y0 = max(top[x0 + dx] - dy for dx, dy in s)
        y0 = max(y0, 0)
        cells = [(x0 + dx, y0 + dy) for dx, dy in s]
        if max(y for x, y in cells) >= 60:
            continue
        cellset = set(cells)
        sup = set()
        for x, y in cells:
            if (x, y - 1) in cellset:
                continue
            if y - 1 < 0:
                sup.add("g")
            elif (x, y - 1) in grid:
                sup.add(grid[(x, y - 1)][0])
        if npieces == 0:
            if sup != {"g"}:
                continue
        else:
            if len(sup) != 1 or "g" in sup:
                continue
        nd = set()
        for x, y in cells:
            for ddx, ddy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p = (x + ddx, y + ddy)
                if p in grid:
                    nd.add(grid[p][1])
        avail = [d for d in "123456789" if d not in nd]
        if not avail:
            continue
        d = draw(st.sampled_from(avail))
        npieces += 1
        for c in cells:
            grid[c] = (npieces, d)
            top[c[0]] = max(top[c[0]], c[1] + 1)
    if npieces == 0:
        # guarantee at least one piece
        if w >= 4:
            for x in range(4):
                grid[(x, 0)] = (1, "1")
                top[x] = 1
        else:
            for y in range(4):
                grid[(0, y)] = (1, "1")
            top[0] = 4
    maxh = max(top)
    extra = draw(st.integers(0, 2))
    h = min(60, maxh + extra)
    return _render(w, h, grid)


@st.composite
def _all(draw):
    k = draw(st.integers(1, 4))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0 0\n"


def inputs():
    return _all()


_SAMPLE = """4 5
..33
..33
2222
..1.
.111
5 7
....1
.1..1
.1..1
11..1
.2222
..111
...1.
3 6
.3.
233
23.
22.
.11
.11
4 3
2222
..11
..11
4 5
.3..
33..
322.
2211
.11.
3 3
222
2.1
111
3 4
11.
11.
.2.
222
3 4
.11
.11
.2.
222
2 7
11
.1
21
22
23
.3
33
2 3
1.
11
.1
0 0
"""

EXAMPLES = [
    _SAMPLE,
    "1 4\n1\n1\n1\n1\n0 0\n",
    "4 1\n1111\n0 0\n",
    "10 1\n1111......\n0 0\n",
    "1 60\n" + "".join(("1\n" if (i // 4) % 2 == 0 else "2\n") for i in range(60)) + "0 0\n",
    "10 2\n11112222..\n...3333...\n0 0\n",
    "4 3\n2222\n..11\n..11\n0 0\n",
    "4 5\n..33\n..33\n2222\n..1.\n.111\n2 3\n1.\n11\n.1\n0 0\n",
]
