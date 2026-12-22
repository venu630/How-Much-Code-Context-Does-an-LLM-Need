from hypothesis import strategies as st


def _fmt(n, balls):
    return str(n) + "\n" + "".join("%d %d\n" % (x, y) for x, y in balls)


def _big_cycle(n):
    balls = []
    for i in range(1, n + 1):
        balls.append((i, i))
        balls.append((i, i % n + 1))
    return _fmt(n, balls)


def _blocks(n):
    balls = []
    for i in range(1, n + 1, 2):
        balls += [(i, i), (i + 1, i + 1), (i, i + 1), (i + 1, i)]
    return _fmt(n, balls)


def _comb(n):
    balls = [(1, y) for y in range(1, n + 1)] + [(x, 1) for x in range(2, n + 1)] + [(2, 2)]
    return _fmt(n, balls)


EXAMPLES = [
    "2\n1 1\n1 2\n2 1\n2 2\n",
    "4\n3 2\n1 2\n4 1\n4 2\n2 2\n4 4\n2 1\n1 3\n",
    "4\n1 1\n2 2\n3 3\n4 4\n1 2\n2 1\n3 4\n4 3\n",
    "8\n6 2\n5 1\n6 8\n7 8\n6 5\n5 7\n4 3\n1 4\n7 6\n8 3\n2 8\n3 6\n3 2\n8 5\n1 5\n5 8\n",
    "3\n1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n",
    _big_cycle(100),
    _blocks(100),
    _comb(100),
]


@st.composite
def _pseudo(draw, n):
    xs = list(draw(st.permutations(list(range(1, n + 1)))))
    ys = list(draw(st.permutations(list(range(1, n + 1)))))
    balls = []
    while xs:
        rx, ry = len(xs), len(ys)
        if rx < 4 or ry < 4 or draw(st.booleans()):
            kx, ky = rx, ry
        else:
            kx = draw(st.integers(2, rx - 2))
            ky = draw(st.integers(2, ry - 2))
        cx, xs = xs[:kx], xs[kx:]
        cy, ys = ys[:ky], ys[ky:]
        k = draw(st.integers(2, min(kx, ky)))
        for i in range(k):
            balls.append((cx[i], cy[i]))
            balls.append((cx[(i + 1) % k], cy[i]))
        ex = cx[:k]
        ey = cy[:k]
        rest_x = cx[k:]
        rest_y = cy[k:]
        # interleave attachments
        while rest_x or rest_y:
            take_x = bool(rest_x) and (not rest_y or draw(st.booleans()))
            if take_x:
                v = rest_x.pop()
                j = draw(st.integers(0, len(ey) - 1))
                balls.append((v, ey[j]))
                ex.append(v)
            else:
                v = rest_y.pop()
                j = draw(st.integers(0, len(ex) - 1))
                balls.append((ex[j], v))
                ey.append(v)
    return balls


@st.composite
def _random(draw, n):
    total = n * n
    if n <= 4:
        perm = draw(st.permutations(list(range(total))))
        cells = list(perm[:2 * n])
    else:
        cells = draw(st.lists(st.integers(0, total - 1), min_size=2 * n,
                              max_size=2 * n, unique=True))
    return [(c // n + 1, c % n + 1) for c in cells]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 100)))
    mode = draw(st.sampled_from(["pseudo", "pseudo", "random"]))
    if mode == "pseudo":
        balls = draw(_pseudo(n))
    else:
        balls = draw(_random(n))
    balls = list(draw(st.permutations(balls)))
    return _fmt(n, balls)


def inputs():
    return _gen()
