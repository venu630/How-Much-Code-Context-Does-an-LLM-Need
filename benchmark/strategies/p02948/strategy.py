import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, m, jobs):
    lines = [f"{n} {m}"]
    for a, b in jobs:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 4\n4 3\n4 1\n2 2\n",
    "5 3\n1 2\n1 3\n1 4\n2 1\n2 3\n",
    "1 1\n2 1\n",
    "1 1\n1 10000\n",
    "1 100000\n100000 10000\n",
    "4 2\n1 5\n1 5\n2 5\n2 5\n",
    _fmt(200, 200, [((i * 37) % 200 + 1, (i * 7919) % 10000 + 1) for i in range(200)]),
    _fmt(10, 5, [(100000, 10000)] * 5 + [(1, 1)] * 5),
    _fmt(50, 3000, [((i * 61) % 3000 + 1, (i * 13) % 100 + 1) for i in range(50)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    m = draw(st.one_of(
        st.integers(1, 10),
        st.integers(1, 300),
        st.integers(1, 5000),
        st.sampled_from([1, 2, 3, 100, 1000]),
    ))
    amax_mode = draw(st.integers(0, 3))
    small_b = draw(st.booleans())
    jobs = []
    for _ in range(n):
        if amax_mode == 0:
            a = draw(st.integers(1, max(1, min(m, 100000))))
        elif amax_mode == 1:
            a = draw(st.integers(1, min(100000, m + 5)))
        elif amax_mode == 2:
            a = draw(st.integers(1, 100000))
        else:
            a = draw(st.integers(max(1, m - 3), min(100000, m + 1)))
        if small_b:
            b = draw(st.integers(1, 5))
        else:
            b = draw(st.integers(1, 10000))
        jobs.append((a, b))
    return _fmt(n, m, jobs)


def inputs():
    return _gen()
