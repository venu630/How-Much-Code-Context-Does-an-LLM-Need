from hypothesis import strategies as st


def _fmt(n, W, E, F):
    lines = [str(n)]
    for r in W:
        lines.append(" ".join(map(str, r)))
    for r in E:
        lines.append(" ".join(map(str, r)))
    for r in F:
        lines.append(r)
    return "\n".join(lines) + "\n"


def _grid_const(n, v):
    return [[v] * n for _ in range(n)]


EXAMPLES = [
    "3\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\no.o\n...\n.o.\n",
    "4\n1 2 3 4\n1 2 3 4\n1 2 3 4\n1 2 3 4\n1 2 3 4\n1 2 3 4\n1 2 3 4\n1 2 3 4\noooo\noooo\noooo\noooo\n",
    "3\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\no..\n.o.\n..o\n",
    "1\n1000\n1000\n.\n",
    "1\n5\n7\no\n",
    "2\n1000 1\n1 1000\n1000 1000\n1000 1000\noo\noo\n",
    _fmt(30, [[(i * 37 + j * 11) % 1000 + 1 for j in range(30)] for i in range(30)],
         [[(i * 13 + j * 29) % 1000 + 1 for j in range(30)] for i in range(30)],
         ["".join('o' if (i * j + i + j) % 3 == 0 else '.' for j in range(30)) for i in range(30)]),
    _fmt(20, _grid_const(20, 1000), _grid_const(20, 1), ["." * 20 for _ in range(20)]),
    _fmt(20, _grid_const(20, 1), _grid_const(20, 1000), ["o" * 20 for _ in range(20)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=25))
    mode = draw(st.sampled_from(["any", "small", "const"]))
    if mode == "any":
        cv = st.integers(min_value=1, max_value=1000)
    elif mode == "small":
        cv = st.integers(min_value=1, max_value=5)
    else:
        c = draw(st.integers(min_value=1, max_value=1000))
        cv = st.just(c)
    W = [[draw(cv) for _ in range(n)] for _ in range(n)]
    E = [[draw(cv) for _ in range(n)] for _ in range(n)]
    fmode = draw(st.sampled_from(["random", "empty", "full", "perm", "dense", "sparse"]))
    if fmode == "empty":
        F = ["." * n for _ in range(n)]
    elif fmode == "full":
        F = ["o" * n for _ in range(n)]
    elif fmode == "perm":
        perm = draw(st.permutations(list(range(n))))
        F = ["".join('o' if j == perm[i] else '.' for j in range(n)) for i in range(n)]
    else:
        p = {"random": 0.5, "dense": 0.8, "sparse": 0.15}[fmode]
        thr = int(p * 100)
        F = []
        for i in range(n):
            row = "".join('o' if draw(st.integers(0, 99)) < thr else '.' for _ in range(n))
            F.append(row)
    return _fmt(n, W, E, F)


def inputs():
    return _gen()
