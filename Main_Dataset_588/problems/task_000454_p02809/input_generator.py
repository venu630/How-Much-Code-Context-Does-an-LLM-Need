import hypothesis.strategies as st


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


def _star(n, x, other):
    a = []
    for i in range(1, n + 1):
        if i == x:
            a.append(other)
        else:
            a.append(x)
    return a


EXAMPLES = [
    "4\n2 3 4 1\n",
    "2\n2 1\n",
    "13\n2 3 4 5 6 7 8 9 10 11 12 13 12\n",
    _fmt(_star(9, 9, 1)),
    _fmt(_star(10, 5, 3)),
    _fmt(_star(200, 200, 1)),
    _fmt(_star(200, 150, 7)),
    _fmt([2] + [1] * 9),
    "3\n3 3 1\n",
    _fmt([(i % 200) + 1 for i in range(1, 201)]),
]


def _rand_val(draw, n, i):
    # value in [1, n] not equal to i
    v = draw(st.integers(1, n - 1))
    return v if v < i else v + 1


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["star", "star", "star", "starnoise", "random", "small"]))
    if mode == "small":
        n = draw(st.integers(2, 8))
    else:
        n = draw(st.sampled_from([9, 10, 11, 12, 15, 20]) | st.integers(9, 200))
    a = []
    if mode in ("star", "starnoise"):
        x = draw(st.integers(2, n))
        if draw(st.booleans()):
            x = draw(st.integers(max(2, n - 7), n))
        other = _rand_val(draw, n, x)
        a = _star(n, x, other)
        if mode == "starnoise":
            # perturb some entries in a prefix
            cut = draw(st.integers(0, max(0, n - 8)))
            cnt = draw(st.integers(0, cut))
            for _ in range(cnt):
                i = draw(st.integers(1, max(1, cut)))
                if i == x:
                    continue
                a[i - 1] = _rand_val(draw, n, i)
    else:
        for i in range(1, n + 1):
            a.append(_rand_val(draw, n, i))
    return _fmt(a)


def inputs():
    return _gen()
