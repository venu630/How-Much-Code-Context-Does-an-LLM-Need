# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, tests):
    lines = [str(n)]
    for i in range(n):
        lines.append(str(len(tests[i])))
        for x, y in tests[i]:
            lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1\n2 1\n1\n1 1\n1\n2 0\n",
    "3\n2\n2 1\n3 0\n2\n3 1\n1 0\n2\n1 1\n2 0\n",
    "2\n1\n2 0\n1\n1 0\n",
    "1\n0\n",
    "2\n0\n0\n",
    _fmt(10, [[((i + 1) % 10 + 1, i % 2)] for i in range(10)]),
    _fmt(6, [[(j + 1, 1) for j in range(6) if j != i] for i in range(6)]),
    _fmt(6, [[(j + 1, 0) for j in range(6) if j != i] for i in range(6)]),
    _fmt(12, [[]] * 11 + [[(1, 1), (2, 0), (3, 1)]]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(2, 5), st.integers(11, 15)))
    if n >= 13:
        max_per = 2
    elif n >= 11:
        max_per = 3
    else:
        max_per = n - 1
    tests = []
    for i in range(n):
        others = [j + 1 for j in range(n) if j != i]
        k = draw(st.integers(0, min(max_per, len(others))))
        chosen = draw(st.lists(st.sampled_from(others), min_size=k, max_size=k, unique=True)) if k > 0 else []
        ys = draw(st.lists(st.integers(0, 1), min_size=len(chosen), max_size=len(chosen)))
        tests.append(list(zip(chosen, ys)))
    if n >= 2 and all(len(t) == 0 for t in tests) and draw(st.integers(0, 9)) < 8:
        i = draw(st.integers(0, n - 1))
        others = [j + 1 for j in range(n) if j != i]
        x = draw(st.sampled_from(others))
        y = draw(st.integers(0, 1))
        tests[i] = [(x, y)]
    return _fmt(n, tests)


def inputs():
    return _gen()
