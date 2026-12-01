import hypothesis.strategies as st


def _fmt(datasets):
    lines = []
    for s in datasets:
        lines.append(str(len(s)))
        lines.append(" ".join(map(str, s)))
    lines.append("0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    _fmt([[4, 5, 1, 1, 4, 5, 12, 3, 5, 4]]),
    _fmt([[1]]),
    _fmt([[100]]),
    _fmt([[3, 4, 1, 5, 9, 2, 6, 5, 3]]),
    _fmt([[1] * 12, [100] * 12]),
    _fmt([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]]),
    _fmt([[2, 7, 7, 2, 2, 5, 9, 9, 9, 9, 3, 1], [4, 4, 4, 4], [1, 2]]),
    _fmt([[1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4], [100, 99, 100, 99, 1, 1, 1, 50, 50, 50, 50, 50]]),
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = st.integers(min_value=1, max_value=100)
    elif mode == 1:
        hi = draw(st.integers(min_value=1, max_value=6))
        vals = st.integers(min_value=1, max_value=hi)
    elif mode == 2:
        pool = draw(st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=5))
        vals = st.sampled_from(pool)
    else:
        vals = st.sampled_from([1, 100, 50, 99, 2])
    return draw(st.lists(vals, min_size=n, max_size=n))


@st.composite
def _input(draw):
    datasets = draw(st.lists(_dataset(), min_size=1, max_size=10))
    return _fmt(datasets)


def inputs():
    return _input()
