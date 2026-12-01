import hypothesis.strategies as st

DIRS = {'>': (1, 0), '<': (-1, 0), 'v': (0, 1), '^': (0, -1)}


def _allowed(x, y, H, W):
    res = []
    for c, (dx, dy) in DIRS.items():
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H:
            res.append(c)
    return res


@st.composite
def _dataset(draw):
    H = draw(st.integers(1, 25))
    W = draw(st.integers(1, 25))
    dot_bias = draw(st.integers(0, 10))
    M = []
    for y in range(H):
        row = []
        for x in range(W):
            al = _allowed(x, y, H, W)
            if not al or draw(st.integers(0, 10)) < dot_bias:
                row.append('.')
            else:
                row.append(draw(st.sampled_from(al)))
        M.append(row)
    mode = draw(st.integers(0, 2))
    if mode > 0:
        # random walk from (0,0) writing arrows
        steps = draw(st.integers(0, 60))
        x, y = 0, 0
        visited = set()
        for _ in range(steps):
            al = _allowed(x, y, H, W)
            if not al:
                break
            if (x, y) in visited:
                break
            visited.add((x, y))
            c = draw(st.sampled_from(al))
            M[y][x] = c
            dx, dy = DIRS[c]
            x, y = x + dx, y + dy
        if (x, y) not in visited and draw(st.booleans()):
            M[y][x] = '.'
    lines = ["%d %d" % (H, W)] + ["".join(r) for r in M]
    return "\n".join(lines)


@st.composite
def _input(draw):
    n = draw(st.integers(1, 3))
    ds = [draw(_dataset()) for _ in range(n)]
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _input()


EXAMPLES = [
    "10 10\n>>>v..>>>v\n...v..^..v\n>>>>>>^..v\n.........v\n.v<<<<...v\n.v.v.^...v\n.v.v.^<<<<\n.v.v.....v\n.>>>>>>>>v\n..........\n0 0\n",
    "6 10\n>>>>>>>>>v\n.........v\n.........v\n>>>>v....v\n^...v....v\n^<<<<<<<<<\n0 0\n",
    "1 1\n.\n0 0\n",
    "1 2\n><\n0 0\n",
    "2 2\n>v\n^<\n0 0\n",
    "1 5\n>>>>.\n0 0\n",
    "3 1\nv\nv\n.\n2 2\n.v\n^<\n0 0\n",
    "4 4\nv...\nv...\nv...\n>>>.\n4 4\n>>>v\n^..v\n^..v\n^<<<\n0 0\n",
]
