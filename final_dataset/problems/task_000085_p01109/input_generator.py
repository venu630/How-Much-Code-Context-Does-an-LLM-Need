import hypothesis.strategies as st

SAMPLE = """7
15 15 15 15 15 15 15
4
10 20 30 60
10
1 1 1 1 1 1 1 1 1 100
7
90 90 90 90 90 90 10
7
2 7 1 8 2 8 4
0
"""


def _fmt(datasets):
    out = []
    for a in datasets:
        out.append(str(len(a)))
        out.append(" ".join(map(str, a)))
    out.append("0")
    return "\n".join(out) + "\n"


EXAMPLES = [
    SAMPLE,
    _fmt([[1, 1]]),
    _fmt([[1, 100000]]),
    _fmt([[100000, 100000, 100000]]),
    _fmt([[1] * 199 + [100000]]),
    _fmt([[100000] * 199 + [1]]),
    _fmt([[(i * 7919) % 100000 + 1 for i in range(200)]]),
    _fmt([[3, 3], [1, 2, 3], [2, 2, 2, 5], [5, 1]]),
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    kind = draw(st.integers(min_value=0, max_value=4))
    if kind == 0:
        a = draw(st.lists(st.integers(1, 100000), min_size=n, max_size=n))
    elif kind == 1:
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif kind == 2:
        v = draw(st.integers(1, 100000))
        a = [v] * n
    elif kind == 3:
        # mostly small with a few outliers
        a = draw(st.lists(st.sampled_from([1, 2, 100000]), min_size=n, max_size=n))
    else:
        # values constructed so the average is exactly some element
        m = draw(st.integers(1, 50000))
        half = n // 2
        ds = draw(st.lists(st.integers(0, m - 1), min_size=half, max_size=half))
        a = []
        for d in ds:
            a.append(m - d)
            a.append(m + d)
        if n % 2:
            a.append(m)
        a = draw(st.permutations(a))
    return list(a)


@st.composite
def _inputs(draw):
    k = draw(st.integers(min_value=1, max_value=8))
    datasets = [draw(_dataset()) for _ in range(k)]
    return _fmt(datasets)


def inputs():
    return _inputs()
