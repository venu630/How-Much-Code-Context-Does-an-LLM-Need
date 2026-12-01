import hypothesis.strategies as st


def _empties_connected(grid, R, C):
    start = None
    cnt = 0
    for i in range(R):
        for j in range(C):
            if not grid[i][j]:
                cnt += 1
                if start is None:
                    start = (i, j)
    if cnt == 0:
        return True
    seen = [[False] * C for _ in range(R)]
    seen[start[0]][start[1]] = True
    stack = [start]
    got = 1
    while stack:
        i, j = stack.pop()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < R and 0 <= b < C and not grid[a][b] and not seen[a][b]:
                seen[a][b] = True
                got += 1
                stack.append((a, b))
    return got == cnt


@st.composite
def _grid(draw):
    small = draw(st.booleans())
    if small:
        R = draw(st.integers(1, 6))
        C = draw(st.integers(1, 6))
    else:
        R = draw(st.integers(1, 25))
        C = draw(st.integers(1, 25))
    total = R * C
    target = draw(st.integers(1, min(total, 220)))
    grid = [[False] * C for _ in range(R)]
    si = draw(st.integers(0, R - 1))
    sj = draw(st.integers(0, C - 1))
    grid[si][sj] = True
    count = 1
    while count < target:
        frontier = []
        seen = set()
        for i in range(R):
            for j in range(C):
                if grid[i][j]:
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = i + di, j + dj
                        if 0 <= a < R and 0 <= b < C and not grid[a][b] and (a, b) not in seen:
                            seen.add((a, b))
                            frontier.append((a, b))
        if not frontier:
            break
        idx = draw(st.integers(0, len(frontier) - 1))
        added = False
        for k in range(len(frontier)):
            a, b = frontier[(idx + k) % len(frontier)]
            grid[a][b] = True
            if _empties_connected(grid, R, C):
                added = True
                break
            grid[a][b] = False
        if not added:
            break
        count += 1
    lines = ["%d %d" % (R, C)]
    for i in range(R):
        lines.append("".join('#' if grid[i][j] else '.' for j in range(C)))
    return "\n".join(lines) + "\n"


def inputs():
    return _grid()


def _t_shape():
    R = C = 20
    rows = []
    for i in range(R):
        row = []
        for j in range(C):
            if i == 0 or (j == 10 and i <= 18):
                row.append('#')
            else:
                row.append('.')
        rows.append("".join(row))
    return "20 20\n" + "\n".join(rows) + "\n"


EXAMPLES = [
    "5 5\n.....\n.#.#.\n.###.\n.#.#.\n.....\n",
    "4 10\n##########\n....#.....\n....#.....\n..........\n",
    "1 1\n#\n",
    "2 2\n##\n#.\n",
    "3 3\n###\n###\n###\n",
    "1 5\n#####\n",
    "4 5\n#####\n#.#.#\n#.#.#\n.....\n",
    _t_shape(),
]
