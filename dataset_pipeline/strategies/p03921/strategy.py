# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "4 6\n3 1 2 3\n2 4 2\n2 4 6\n1 6\n",
    "4 4\n2 1 2\n2 1 2\n1 3\n2 4 3\n",
    "2 1\n1 1\n1 1\n",
    "2 2\n1 1\n1 2\n",
    "3 5\n5 1 2 3 4 5\n1 3\n2 5 1\n",
    "5 3\n3 3 2 1\n3 1 2 3\n1 2\n2 2 3\n1 1\n",
    "6 10\n2 1 2\n2 3 4\n2 5 6\n2 2 3\n2 4 5\n1 10\n",
    "3 100000\n2 1 100000\n2 100000 50000\n1 50000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        m = draw(st.integers(min_value=1, max_value=5))
    elif mode == 1:
        m = draw(st.integers(min_value=1, max_value=30))
    elif mode == 2:
        m = draw(st.integers(min_value=1, max_value=200))
    else:
        m = draw(st.integers(min_value=1, max_value=100000))
    hi = m if mode != 3 else min(m, draw(st.sampled_from([3, 10, 50, m])))
    hi = max(1, hi)
    lines = ["%d %d" % (n, m)]
    for _ in range(n):
        kmax = min(hi, 6)
        k = draw(st.integers(min_value=1, max_value=kmax))
        langs = draw(st.lists(st.integers(min_value=1, max_value=hi),
                              min_size=k, max_size=k, unique=True))
        lines.append(" ".join(map(str, [k] + langs)))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
