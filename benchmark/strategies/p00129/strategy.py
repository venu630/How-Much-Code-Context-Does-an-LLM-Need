# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n6 6 3\n19 7 4\n21 8 1\n6\n5 4 2 11\n12 4 2 11\n11 9 2 11\n14 3 20 5\n17 9 20 5\n20 10 20 5\n0\n",
    "1\n128 128 10\n2\n0 0 255 255\n128 128 130 130\n0\n",
    "1\n127 127 127\n1\n0 0 255 255\n0\n",
    "2\n10 10 5\n200 200 50\n3\n0 255 255 0\n100 0 100 255\n10 10 200 200\n0\n",
    "3\n6 6 3\n19 7 4\n21 8 1\n6\n5 4 2 11\n12 4 2 11\n11 9 2 11\n14 3 20 5\n17 9 20 5\n20 10 20 5\n1\n1 1 1\n1\n0 0 2 2\n0\n",
    "1\n1 1 1\n1\n0 255 255 255\n0\n",
]


def _on_wall(x, y, walls):
    for (wx, wy, r) in walls:
        if (x - wx) ** 2 + (y - wy) ** 2 == r * r:
            return True
    return False


def _fix_point(x, y, walls):
    if not _on_wall(x, y, walls):
        return x, y
    for d in range(1, 256):
        for dx in range(-d, d + 1):
            for dy in (-d, d):
                for (a, b) in ((x + dx, y + dy), (x + dy, y + dx)):
                    if 0 <= a <= 255 and 0 <= b <= 255 and not _on_wall(a, b, walls):
                        return a, b
    return x, y


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=1, max_value=30))
    walls = []
    for _ in range(n):
        r = draw(st.one_of(st.integers(1, 10), st.integers(1, 127)))
        wx = draw(st.integers(r, 255 - r))
        wy = draw(st.integers(r, 255 - r))
        walls.append((wx, wy, r))
    m = draw(st.integers(min_value=1, max_value=30))
    queries = []
    for _ in range(m):
        if draw(st.booleans()) and walls:
            # place near a wall
            wx, wy, r = walls[draw(st.integers(0, len(walls) - 1))]
            tx = min(255, max(0, wx + draw(st.integers(-r - 5, r + 5))))
            ty = min(255, max(0, wy + draw(st.integers(-r - 5, r + 5))))
        else:
            tx = draw(st.integers(0, 255))
            ty = draw(st.integers(0, 255))
        sx = draw(st.integers(0, 255))
        sy = draw(st.integers(0, 255))
        tx, ty = _fix_point(tx, ty, walls)
        sx, sy = _fix_point(sx, sy, walls)
        if (tx, ty) == (sx, sy):
            found = False
            for (a, b) in ((sx + 1, sy), (sx - 1, sy), (sx, sy + 1), (sx, sy - 1),
                           (sx + 1, sy + 1), (sx - 1, sy - 1), (sx + 1, sy - 1), (sx - 1, sy + 1)):
                if 0 <= a <= 255 and 0 <= b <= 255 and not _on_wall(a, b, walls):
                    sx, sy = a, b
                    found = True
                    break
            if not found:
                continue
        queries.append((tx, ty, sx, sy))
    if not queries:
        # fallback: find any two distinct valid points
        pts = []
        for x in range(256):
            for y in (0, 255):
                if not _on_wall(x, y, walls):
                    pts.append((x, y))
                if len(pts) >= 2:
                    break
            if len(pts) >= 2:
                break
        queries.append((pts[0][0], pts[0][1], pts[1][0], pts[1][1]))
    lines = [str(n)]
    lines += ["%d %d %d" % w for w in walls]
    lines.append(str(len(queries)))
    lines += ["%d %d %d %d" % q for q in queries]
    return "\n".join(lines) + "\n"


@st.composite
def _input(draw):
    k = draw(st.integers(min_value=1, max_value=3))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0\n"


def inputs():
    return _input()
