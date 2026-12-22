import hypothesis.strategies as st

INF = float('inf')


def _fmt(datasets):
    out = []
    for g in datasets:
        m = len(g)
        n = len(g[0])
        out.append("%d %d" % (n, m))
        out.extend(g)
    out.append("0 0")
    return "\n".join(out) + "\n"


def _sim_ok(rows, cap=30000):
    """Simulate the reference algorithm with a step cap. True if it finishes."""
    field = [list(r) for r in rows]
    Y = len(field)
    X = len(field[0])
    sx, sy = 0, 0
    for y, row in enumerate(field):
        if '&' in row:
            sx, sy = row.index('&'), y
    dy = [-1, 1, 0, 0]
    dx = [0, 0, -1, 1]
    d = None
    q = []
    steps = 0
    rounds = 0
    while True:
        rounds += 1
        if rounds > 200:
            return False
        if d is None:
            d = [[INF] * X for _ in range(Y)]
        moats = set()
        Q = []
        if q == []:
            Q.append((sx, sy))
            d[sy][sx] = 0
        else:
            Q.extend(q)
        head = 0
        res = False
        while head < len(Q):
            steps += 1
            if steps > cap:
                return False
            cx, cy = Q[head]
            head += 1
            hit = False
            for i in range(4):
                nx = cx + dx[i]
                ny = cy + dy[i]
                if (not 0 <= nx < X) or (not 0 <= ny < Y):
                    hit = True
                    break
                elif d[ny][nx] == INF:
                    if field[ny][nx] == '#':
                        moats.add((nx, ny))
                    else:
                        Q.append((nx, ny))
                        d[ny][nx] = d[cy][cx] + 1
            if hit:
                res = True
                break
        q = list(moats)
        if res:
            return True
        # fill moat
        while moats:
            steps += 1
            if steps > cap:
                return False
            cx, cy = moats.pop()
            field[cy][cx] = '^'
            for i in range(4):
                nx = cx + dx[i]
                ny = cy + dy[i]
                if 0 <= nx < X and 0 <= ny < Y and field[ny][nx] == '#':
                    moats.add((nx, ny))


def _make_safe(rows):
    if _sim_ok(rows):
        return rows
    g = [list(r) for r in rows]
    for y, r in enumerate(g):
        if '&' in r:
            tx = r.index('&')
            for x in range(tx):
                g[y][x] = '.'
            break
    return ["".join(r) for r in g]


def _border_box(n, m):
    g = []
    for y in range(m):
        if y == 0 or y == m - 1:
            g.append("#" * n)
        else:
            g.append("#" + "." * (n - 2) + "#")
    r = list(g[m // 2])
    r[n // 2] = "&"
    g[m // 2] = "".join(r)
    return g


def _inner_box(n, m):
    g = []
    for y in range(m):
        if y == 0 or y == m - 1:
            g.append("." * n)
        elif y == 1 or y == m - 2:
            g.append("." + "#" * (n - 2) + ".")
        else:
            g.append(".#" + "." * (n - 4) + "#.")
    r = list(g[m // 2])
    r[n // 2] = "&"
    g[m // 2] = "".join(r)
    return g


SAMPLE_SAFE = """5 5
.###.
#...#
#.&.#
#...#
.###.
9 10
#########
........#
#######.#
#.....#.#
#.###.#.#
#.#&#.#.#
#.#...#.#
#.#####.#
#.......#
#########
9 3
###...###
#.#.&.#.#
###...###
0 0
"""

_open100 = ["." * 100 for _ in range(100)]
_open100[50] = "." * 50 + "&" + "." * 49

EXAMPLES = [
    SAMPLE_SAFE,
    _fmt([["&"]]),
    _fmt([["#&#"]]),
    _fmt([["###", "#&#", "###"]]),
    _fmt([_border_box(100, 100)]),
    _fmt([_inner_box(100, 100)]),
    _fmt([_open100]),
    _fmt([["&" + "#" * 99], ["#####", "#...#", "#.&.#", "#...#", "#####"]]),
]


@st.composite
def _random_grid(draw):
    n = draw(st.integers(1, 30))
    m = draw(st.integers(1, 30))
    density = draw(st.sampled_from([0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0]))
    k = int(density * 10)
    pool = ["#"] * k + ["."] * (10 - k)
    cells = draw(st.lists(st.sampled_from(pool), min_size=n * m, max_size=n * m))
    tx = draw(st.integers(0, n - 1))
    ty = draw(st.integers(0, m - 1))
    cells[ty * n + tx] = "&"
    return ["".join(cells[r * n:(r + 1) * n]) for r in range(m)]


@st.composite
def _boxed_grid(draw):
    n = draw(st.integers(3, 30))
    m = draw(st.integers(3, 30))
    density = draw(st.sampled_from([0.0, 0.1, 0.2, 0.3, 0.5]))
    k = int(density * 10)
    pool = ["#"] * k + ["."] * (10 - k)
    g = [["#"] * n for _ in range(m)]
    for y in range(1, m - 1):
        for x in range(1, n - 1):
            g[y][x] = draw(st.sampled_from(pool))
    tx = draw(st.integers(1, n - 2))
    ty = draw(st.integers(1, m - 2))
    g[ty][tx] = "&"
    # occasionally open a gap in the border
    if draw(st.booleans()):
        x = draw(st.integers(0, n - 1))
        g[0][x] = "."
    return ["".join(r) for r in g]


@st.composite
def _dataset_list(draw):
    cnt = draw(st.integers(1, 5))
    ds = []
    for _ in range(cnt):
        g = draw(st.one_of(_random_grid(), _boxed_grid()))
        ds.append(_make_safe(g))
    return _fmt(ds)


def inputs():
    return _dataset_list()
