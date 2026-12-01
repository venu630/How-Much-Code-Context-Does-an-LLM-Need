import math
import string
import itertools
from hypothesis import strategies as st

_D = [
    (1, 5, 2, 3, 0, 4),
    (3, 1, 0, 5, 4, 2),
    (4, 0, 2, 3, 5, 1),
    (2, 1, 5, 0, 4, 3),
]
_P_DICE = (0, 0, 0, 1, 1, 2, 2, 3) * 3
_SS = string.digits + string.ascii_uppercase + string.ascii_lowercase

_P = [
    [0, 3, 4], [0, 2, 3], [0, 1, 2], [0, 4, 1],
    [3, 2, 5], [2, 1, 5], [1, 4, 5], [4, 3, 5],
]

_NETS_RAW = [
    ["#...", "####", "#..."],
    ["#...", "####", ".#.."],
    ["#...", "####", "..#."],
    ["#...", "####", "...#"],
    [".#..", "####", ".#.."],
    [".#..", "####", "..#."],
    ["##..", ".###", ".#.."],
    ["##..", ".###", "..#."],
    ["##..", ".###", "...#"],
    ["##..", ".##.", "..##"],
    ["###..", "..###"],
]


def _rot_list(L, k):
    return [L[e] for e in _D[k]]


def _enum_dice(L0):
    L = list(L0)
    out = []
    for k in _P_DICE:
        out.append(tuple(L))
        L = [L[e] for e in _D[k]]
    return out


def _dice_graph():
    DA = _enum_dice([0, 1, 2, 3, 4, 5])
    DM = {e: i for i, e in enumerate(DA)}
    G = [[DM[tuple(_rot_list(ds, i))] for i in range(4)] for ds in DA]
    return DA, G


def _net_cells(rows):
    return [(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == '#']


def _transform(cells, t):
    res = []
    for r, c in cells:
        if t & 4:
            r, c = c, r
        if t & 1:
            r = -r
        if t & 2:
            c = -c
        res.append((r, c))
    mr = min(r for r, c in res)
    mc = min(c for r, c in res)
    return sorted((r - mr, c - mc) for r, c in res)


def _fold(cells):
    DA, DG = _dice_graph()
    dd = ((0, -1), (1, 0), (0, 1), (-1, 0))
    cs = set(cells)
    start = min(cells)
    seen = {start}
    q = [(start[1], start[0], 0)]
    res = {}
    h = 0
    while h < len(q):
        x, y, k = q[h]
        h += 1
        res[(y, x)] = DA[k][0]
        for e, (dx, dy) in enumerate(dd):
            nx, ny = x + dx, y + dy
            if (ny, nx) in cs and (ny, nx) not in seen:
                seen.add((ny, nx))
                q.append((nx, ny, DG[k][e]))
    return res


@st.composite
def _sheet(draw):
    mode = draw(st.sampled_from(["yes", "yes", "swap", "dup", "random"]))
    colors = draw(st.lists(st.sampled_from(_SS), min_size=6, max_size=6, unique=True))
    corner_perm = draw(st.permutations(list(range(8))))
    # build die face lists (index v -> char)
    dice = []
    if mode == "random":
        pool_size = draw(st.integers(1, 10))
        pool = draw(st.lists(st.sampled_from(_SS), min_size=pool_size, max_size=pool_size, unique=True))
        for _ in range(8):
            if draw(st.booleans()):
                cols = draw(st.lists(st.sampled_from(pool), min_size=3, max_size=3))
                faces = cols + ['#'] * 3
                faces = list(draw(st.permutations(faces)))
            else:
                faces = draw(st.lists(st.sampled_from(pool + ['#']), min_size=6, max_size=6))
            dice.append(faces)
    else:
        for i in range(8):
            ci = corner_perm[i]
            faces = [colors[_P[ci][0]], colors[_P[ci][1]], colors[_P[ci][2]], '#', '#', '#']
            dice.append(faces)
        if mode == "swap":
            j = draw(st.integers(0, 7))
            a, b = draw(st.sampled_from([(0, 1), (1, 2), (0, 2)]))
            dice[j][a], dice[j][b] = dice[j][b], dice[j][a]
        elif mode == "dup":
            j = draw(st.integers(0, 7))
            k = draw(st.integers(0, 7))
            dice[j] = list(dice[k])
        rd = []
        for faces in dice:
            r = draw(st.integers(0, 23))
            rd.append(list(_enum_dice(faces)[r]))
        dice = rd
    ncols = draw(st.integers(1, 8))
    nrows = (8 + ncols - 1) // ncols
    padh = draw(st.integers(0, 50 - 6 * nrows))
    padw = draw(st.integers(0, 50 - 6 * ncols))
    padh = min(padh, 2)
    padw = min(padw, 2)
    H = 6 * nrows + padh
    W = 6 * ncols + padw
    grid = [['.'] * W for _ in range(H)]
    for i in range(8):
        ni = draw(st.integers(0, len(_NETS_RAW) - 1))
        t = draw(st.integers(0, 7))
        cells = _transform(_net_cells(_NETS_RAW[ni]), t)
        h = max(r for r, c in cells) + 1
        w = max(c for r, c in cells) + 1
        oy = draw(st.integers(0, 5 - h))
        ox = draw(st.integers(0, 5 - w))
        sr = (i // ncols) * 6 + oy
        sc = (i % ncols) * 6 + ox
        absc = [(r + sr, c + sc) for r, c in cells]
        fm = _fold(absc)
        for (r, c), v in fm.items():
            grid[r][c] = dice[i][v]
    lines = ["%d %d" % (H, W)] + ["".join(row) for row in grid]
    return "\n".join(lines) + "\n"


def inputs():
    return _sheet()


EXAMPLES = [
    "3 40\n"
    ".a....a....a....a....f....f....f....f...\n"
    "#bc#.#cd#.#de#.#eb#.#cb#.#dc#.#ed#.#be#.\n"
    ".#....#....#....#....#....#....#....#...\n",
    "5 35\n"
    ".a....a....a....a....f....f....f...\n"
    "#bc#.#cd#.#de#.#eb#.#cb#.#dc#.#ed#.\n"
    ".#..f.#....#....#....#....#....#...\n"
    "..e##..............................\n"
    ".b#................................\n",
    "3 40\n"
    ".a....a....a....a....f....f....f....f...\n"
    "#bc#.#cd#.#de#.#eb#.#cb#.#dc#.#ed#.#eb#.\n"
    ".#....#....#....#....#....#....#....#...\n",
    "3 40\n"
    ".#....#....#....#....#....#....#....#...\n"
    "####.####.####.####.####.####.####.####.\n"
    ".#....#....#....#....#....#....#....#...\n",
    "5 41\n"
    ".........................................\n"
    ".Z....Z....Z....Z....9....9....9....9....\n"
    "#Ab#.#bc#.#cd#.#dA#.#bA#.#cb#.#dc#.#Ad#..\n"
    ".#....#....#....#....#....#....#....#....\n"
    ".........................................\n",
    "3 40\n"
    ".a....a....a....a....f....f....f....f...\n"
    "#bc#.#cd#.#de#.#eb#.#cb#.#dc#.#ed#.#bg#.\n"
    ".#....#....#....#....#....#....#....#...\n",
]
