import hypothesis.strategies as st

SAMPLE = """9
1 3 6 13 15 18 19 29 31
10
4
1 8
7 3
6 7
8 5
"""


def _fmt(xs, L, qs):
    lines = [str(len(xs)), " ".join(map(str, xs)), str(L), str(len(qs))]
    lines += ["%d %d" % (a, b) for a, b in qs]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    _fmt([1, 2], 1, [(1, 2), (2, 1)]),
    _fmt([1, 1000000000], 1000000000, [(2, 1)]),
    _fmt(list(range(1, 201)), 1, [(1, 200), (200, 1), (57, 58), (100, 3)]),
    _fmt([1 + 5 * i for i in range(150)], 5, [(1, 150), (150, 1), (10, 90)]),
    _fmt([1 + 3 * i for i in range(100)], 1000000000, [(1, 100), (50, 2)]),
    _fmt([1, 2, 4, 7, 11, 16, 22, 29, 37, 46], 10, [(1, 10), (10, 1), (3, 8), (5, 6)]),
    _fmt([1, 3, 5, 6, 8, 10, 11, 13], 3, [(i, j) for i in range(1, 9) for j in range(1, 9) if i != j]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    L = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=10 ** 9),
    ))
    gmax = min(L, 4_000_000)
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        gaps = draw(st.lists(st.integers(min_value=1, max_value=gmax), min_size=n - 1, max_size=n - 1))
    elif mode == 1:
        gaps = draw(st.lists(st.sampled_from(sorted({1, gmax, max(1, gmax // 2)})), min_size=n - 1, max_size=n - 1))
    else:
        g = draw(st.integers(min_value=1, max_value=gmax))
        gaps = [g] * (n - 1)
    x1 = draw(st.integers(min_value=1, max_value=100))
    xs = [x1]
    for g in gaps:
        xs.append(xs[-1] + g)
    q = draw(st.integers(min_value=1, max_value=200))
    qs = []
    for _ in range(q):
        a = draw(st.integers(min_value=1, max_value=n))
        b = draw(st.integers(min_value=1, max_value=n - 1))
        if b >= a:
            b += 1
        qs.append((a, b))
    return _fmt(xs, L, qs)


def inputs():
    return _gen()
