import math
import string
import itertools
from hypothesis import strategies as st

VALID = [(t, f) for t in range(1, 7) for f in range(1, 7) if t != f and t + f != 7]


def _fmt(datasets):
    lines = []
    for ds in datasets:
        lines.append(str(len(ds)))
        for t, f in ds:
            lines.append(f"{t} {f}")
    lines.append("0")
    return "\n".join(lines) + "\n"


SAMPLE = """4
6 4
6 4
6 4
6 4
2
5 3
5 3
8
4 2
4 2
4 2
4 2
4 2
4 2
4 2
4 2
6
4 6
1 5
2 3
5 3
2 4
4 2
0
"""

EXAMPLES = [
    SAMPLE,
    _fmt([[(1, 2)]]),
    _fmt([[(6, 4)] * 100]),
    _fmt([[p] for p in VALID]),
    _fmt([VALID * 4]),
    _fmt([[(5, 3)] * 50, [(6, 5)] * 30, [(3, 1)] * 20]),
    _fmt([[(VALID[(i * 7) % 24]) for i in range(100)]]),
    _fmt([[(2, 1), (1, 3), (3, 2)], [(4, 5)] * 9]),
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100), st.just(100)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        p = draw(st.sampled_from(VALID))
        return [p] * n
    if mode == 1:
        sub = draw(st.lists(st.sampled_from(VALID), min_size=1, max_size=3))
        return [draw(st.sampled_from(sub)) for _ in range(n)]
    return draw(st.lists(st.sampled_from(VALID), min_size=n, max_size=n))


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 5))
    datasets = [draw(_dataset()) for _ in range(k)]
    return _fmt(datasets)


def inputs():
    return _inputs()
