import hypothesis.strategies as st


def _build(choices):
    a = []
    for j in choices:
        a.insert(j - 1, j)
    return a


def _fmt(b):
    return f"{len(b)}\n{' '.join(map(str, b))}\n"


EXAMPLES = [
    "3\n1 2 1\n",
    "2\n2 2\n",
    "9\n1 1 1 2 2 1 2 3 2\n",
    "1\n1\n",
    "1\n1\n".replace("1\n1", "1\n1"),
    _fmt([1] * 100),
    _fmt(_build(list(range(1, 101)))),
    _fmt([1] + [100] * 99),
    _fmt(_build([1 + (i * 7) % (i + 1) for i in range(100)])),
    _fmt(_build([(i // 2) + 1 for i in range(100)])),
]


@st.composite
def _valid(draw):
    n = draw(st.integers(1, 100))
    choices = []
    mode = draw(st.sampled_from(["any", "small", "large"]))
    for i in range(1, n + 1):
        if mode == "small":
            j = draw(st.integers(1, min(i, 3)))
        elif mode == "large":
            j = draw(st.integers(max(1, i - 2), i))
        else:
            j = draw(st.integers(1, i))
        choices.append(j)
    return _fmt(_build(choices))


@st.composite
def _random(draw):
    n = draw(st.integers(1, 100))
    hi = draw(st.integers(1, n))
    b = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return _fmt(b)


@st.composite
def _perturbed(draw):
    n = draw(st.integers(1, 100))
    choices = [draw(st.integers(1, i)) for i in range(1, n + 1)]
    b = _build(choices)
    k = draw(st.integers(0, n - 1))
    b[k] = draw(st.integers(1, n))
    return _fmt(b)


def inputs():
    return st.one_of(_valid(), _valid(), _random(), _perturbed())
