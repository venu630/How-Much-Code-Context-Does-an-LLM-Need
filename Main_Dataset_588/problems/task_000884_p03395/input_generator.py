import hypothesis.strategies as st


def _fmt(a, b):
    return "%d\n%s\n%s\n" % (len(a), " ".join(map(str, a)), " ".join(map(str, b)))


EXAMPLES = [
    "3\n19 10 14\n0 3 4\n",
    "3\n19 15 14\n0 0 0\n",
    "2\n8 13\n5 13\n",
    "4\n2 0 1 8\n2 0 1 8\n",
    "1\n50\n13\n",
    "1\n0\n0\n",
    "1\n0\n5\n",
    _fmt([50] * 50, [0] * 50),
    _fmt(list(range(1, 51)), [i // 3 for i in range(1, 51)]),
    _fmt([50 - i for i in range(50)], [(50 - i) % 7 for i in range(50)]),
]


@st.composite
def _pair(draw, mode):
    a = draw(st.integers(0, 50))
    if mode == 0:
        # reachable-ish: b <= a, often small
        b = draw(st.one_of(st.integers(0, a), st.integers(0, min(a, 5))))
    elif mode == 1:
        b = a
    elif mode == 2:
        b = draw(st.integers(0, 50))
    else:
        # b = a mod k for some k
        k = draw(st.integers(1, 51))
        b = a % k
    return a, b


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 50))
    style = draw(st.integers(0, 3))
    a, b = [], []
    for _ in range(n):
        if style == 0:
            mode = draw(st.sampled_from([0, 1, 3, 3]))
        elif style == 1:
            mode = draw(st.sampled_from([0, 1, 2, 3]))
        elif style == 2:
            mode = 3
        else:
            mode = draw(st.sampled_from([1, 2]))
        x, y = draw(_pair(mode))
        a.append(x)
        b.append(y)
    return _fmt(a, b)


def inputs():
    return _gen()
