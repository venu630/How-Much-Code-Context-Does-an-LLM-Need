import hypothesis.strategies as st

EXAMPLES = [
    "5\n1 2 1 1 3\n",
    "4\n1 3 2 1\n",
    "5\n1 2 3 4 5\n",
    "1\n1000000000\n",
    "2\n1 1\n",
    "2\n2 1\n",
    "3\n1000000000 1000000000 999999999\n",
    "6\n3 3 3 3 3 3\n",
    "5\n5 4 4 4 5\n",
    "8\n1 2 2 3 3 2 4 4\n",
]


@st.composite
def _walk(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    start = draw(st.integers(min_value=1, max_value=10**9))
    vals = [start]
    for _ in range(n - 1):
        step = draw(st.sampled_from([-2, -1, -1, 0, 0, 0, 1, 1, 2, 5]))
        v = vals[-1] + step
        v = max(1, min(10**9, v))
        vals.append(v)
    return vals


@st.composite
def _random(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    hi = draw(st.sampled_from([3, 10, 1000, 10**9]))
    return draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))


@st.composite
def _sorted_plus(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    vals = sorted(draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n)))
    # maybe introduce a perturbation
    if draw(st.booleans()):
        i = draw(st.integers(min_value=0, max_value=n - 1))
        vals[i] = min(10**9, vals[i] + draw(st.integers(min_value=1, max_value=2)))
    return vals


@st.composite
def _gen(draw):
    vals = draw(st.one_of(_walk(), _walk(), _random(), _sorted_plus()))
    return f"{len(vals)}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
