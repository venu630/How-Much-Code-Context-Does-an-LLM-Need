from hypothesis import strategies as st

SAMPLE = "3\n1000\n342\n0\n5\n2\n2\n9\n11\n932\n5\n300\n1000\n0\n200\n400\n8\n353\n242\n402\n274\n283\n132\n402\n523\n0\n"


def _fmt(datasets):
    lines = []
    for ds in datasets:
        lines.append(str(len(ds)))
        lines.extend(str(x) for x in ds)
    lines.append("0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    _fmt([[0, 0, 0]]),
    _fmt([[1000, 1000, 1000]]),
    _fmt([[0, 1000, 500]]),
    _fmt([[1000] * 100]),
    _fmt([[i * 10 for i in range(100)]]),
    _fmt([[0, 1, 1, 2], [5, 5, 5, 5, 6], [999, 1000, 0]]),
    _fmt([[i % 1001 for i in range(3, 3 + n)] for n in range(3, 23)]),
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(3, 5), st.integers(3, 100)))
    mode = draw(st.sampled_from(["any", "small", "extreme", "same"]))
    if mode == "any":
        vals = draw(st.lists(st.integers(0, 1000), min_size=n, max_size=n))
    elif mode == "small":
        vals = draw(st.lists(st.integers(0, 5), min_size=n, max_size=n))
    elif mode == "extreme":
        vals = draw(st.lists(st.sampled_from([0, 1, 999, 1000]), min_size=n, max_size=n))
    else:
        v = draw(st.integers(0, 1000))
        vals = [v] * n
    return vals


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 20))
    datasets = [draw(_dataset()) for _ in range(k)]
    total = sum(len(d) for d in datasets)
    while total > 1500 and len(datasets) > 1:
        total -= len(datasets.pop())
    return _fmt(datasets)


def inputs():
    return _inputs()
