# MASK_UNREACHABLE
from hypothesis import strategies as st
import math
import itertools
import string


def _sim(h, w, k, a):
    from collections import deque
    d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    sy = sx = None
    for y in range(h):
        for x in range(w):
            if a[y][x] == "S":
                sy, sx = y, x
    bfs = [[-1] * w for _ in range(h)]
    bfs[sy][sx] = 0
    q = deque([(sy, sx)])
    q_ = deque()
    while q:
        y, x = q.popleft()
        f = 0
        for dy, dx in d:
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if a[ny][nx] == "#":
                    f = 1
                    continue
                if bfs[y][x] < k:
                    if bfs[ny][nx] < 0:
                        bfs[ny][nx] = bfs[y][x] + 1
                        q.append((ny, nx))
        if f:
            q_.append((y, x))
    for y in range(h):
        for x in range(w):
            if bfs[y][x] >= 0:
                if y in (0, h - 1) or x in (0, w - 1):
                    return 1
                bfs[y][x] = k
    while q_:
        y, x = q_.popleft()
        for dy, dx in d:
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if bfs[ny][nx] < 0:
                    bfs[ny][nx] = bfs[y][x] + 1
                    q_.append((ny, nx))
    ans = None
    for y in range(h):
        for v in (bfs[y][0], bfs[y][-1]):
            if v >= 0 and (ans is None or v < ans):
                ans = v
    for x in range(w):
        for v in (bfs[0][x], bfs[-1][x]):
            if v >= 0 and (ans is None or v < ans):
                ans = v
    return ans


def _fmt(h, w, k, rows):
    return "%d %d %d\n" % (h, w, k) + "\n".join(rows) + "\n"


EXAMPLES = [
    "3 3 3\n#.#\n#S.\n###\n",
    "3 3 3\n###\n#S#\n###\n",
    "7 7 2\n#######\n#######\n##...##\n###S###\n##.#.##\n###.###\n#######\n",
    "3 3 1\n...\n.S.\n...\n",
    "3 3 9\n###\n#S#\n###\n",
    "5 5 1\n#####\n#####\n##S##\n#####\n#####\n",
    "5 7 2\n#######\n#.....#\n#.#S#.#\n#.....#\n####.##\n",
    "30 30 900\n" + "\n".join(("#" * 15 + "S" + "#" * 14) if i == 15 else "#" * 30 for i in range(30)) + "\n",
    "30 30 3\n" + "\n".join(("#" * 15 + "S" + "#" * 14) if i == 15 else "#" * 30 for i in range(30)) + "\n",
]


@st.composite
def _grid(draw):
    h = draw(st.integers(3, 30))
    w = draw(st.integers(3, 30))
    kind = draw(st.integers(0, 2))
    if kind == 0:
        k = draw(st.integers(1, 5))
    elif kind == 1:
        k = draw(st.integers(1, min(h * w, 30)))
    else:
        k = draw(st.integers(1, h * w))
    p = draw(st.sampled_from([0.0, 0.2, 0.4, 0.6, 0.8, 1.0]))
    sy = draw(st.integers(1, h - 2))
    sx = draw(st.integers(1, w - 2))
    vals = draw(st.lists(st.floats(0, 1, allow_nan=False), min_size=h * w, max_size=h * w))
    rows = []
    for y in range(h):
        r = []
        for x in range(w):
            if (y, x) == (sy, sx):
                r.append("S")
            else:
                r.append("#" if vals[y * w + x] < p else ".")
        rows.append(r)
    try:
        res = _sim(h, w, k, rows)
    except Exception:
        res = None
    if res is None:
        rows = [["#"] * w for _ in range(h)]
        rows[sy][sx] = "S"
    return _fmt(h, w, k, ["".join(r) for r in rows])


def inputs():
    return _grid()
