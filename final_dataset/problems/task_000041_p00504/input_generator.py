from hypothesis import strategies as st


def _monotone_ok(grid, H, W):
    reach = [[False] * W for _ in range(H)]
    for i in range(H):
        for j in range(W):
            if grid[i][j] == '#':
                continue
            if i == 0 and j == 0:
                reach[i][j] = True
            else:
                reach[i][j] = (i > 0 and reach[i - 1][j]) or (j > 0 and reach[i][j - 1])
    return reach[H - 1][W - 1]


@st.composite
def _gen(draw):
    K = draw(st.integers(1, 3))
    mode = draw(st.sampled_from(['small', 'corridor', 'corridor']))
    open_char = st.sampled_from(list('....123456789'))
    if mode == 'small':
        cap = {1: 25, 2: 12, 3: 9}[K]
        H = draw(st.integers(2, 5))
        maxW = min(5, cap // H)
        if maxW < 2:
            H = 2
            maxW = min(5, cap // 2)
        W = draw(st.integers(2, maxW))
        wall_pool = draw(st.sampled_from([
            list('#....123456789'),
            list('##..123456789'),
            list('###.123456789'),
            list('.123456789'),
        ]))
        grid = [[draw(st.sampled_from(wall_pool)) for _ in range(W)] for _ in range(H)]
        moves = draw(st.permutations(['R'] * (W - 1) + ['D'] * (H - 1)))
        i = j = 0
        for m in moves:
            if m == 'R':
                j += 1
            else:
                i += 1
            if grid[i][j] == '#':
                grid[i][j] = draw(open_char)
    else:
        S = {1: 60, 2: 40, 3: 22}[K]
        H = draw(st.integers(2, min(50, S - 2)))
        W = draw(st.integers(2, min(50, S - H)))
        grid = [['#'] * W for _ in range(H)]
        moves = draw(st.permutations(['R'] * (W - 1) + ['D'] * (H - 1)))
        i = j = 0
        for m in moves:
            if m == 'R':
                j += 1
            else:
                i += 1
            grid[i][j] = draw(open_char)
        E = draw(st.integers(0, {1: 4, 2: 3, 3: 2}[K]))
        for _ in range(E):
            r = draw(st.integers(0, H - 1))
            c = draw(st.integers(0, W - 1))
            if grid[r][c] == '#':
                grid[r][c] = draw(open_char)
    grid[0][0] = '.'
    grid[H - 1][W - 1] = '.'
    assert _monotone_ok(grid, H, W)
    lines = ["%d %d %d" % (H, W, K)] + [''.join(row) for row in grid]
    return '\n'.join(lines) + '\n'


def inputs():
    return _gen()


def _corridor50():
    rows = ['.' + '5' * 49]
    for i in range(1, 49):
        rows.append('#' * 49 + '7')
    rows.append('#' * 49 + '.')
    return "50 50 1\n" + '\n'.join(rows) + '\n'


def _stair10():
    rows = []
    for i in range(10):
        row = ['#'] * 10
        row[i] = '9' if i not in (0, 9) else '.'
        if i < 9:
            row[i + 1] = '3'
        rows.append(''.join(row))
    return "10 10 3\n" + '\n'.join(rows) + '\n'


EXAMPLES = [
    "5 4 2\n...#\n.#.#\n.#73\n8##.\n....\n",
    "4 4 3\n.8#9\n9.#.\n.#9.\n....\n",
    "2 2 1\n..\n..\n",
    "2 2 3\n.9\n9.\n",
    "3 3 3\n.98\n9#7\n65.\n",
    "2 50 1\n." + "1" * 49 + "\n" + "#" * 49 + ".\n",
    "3 3 1\n.#9\n...\n9#.\n",
    "2 5 2\n.1234\n5678.\n",
    _corridor50(),
    _stair10(),
]
