# MASK_UNREACHABLE
# Note: the reference does `from fractions import gcd` (removed in Python 3.9),
# so it raises ImportError before reading any input; no input can avoid that.
# The generator below still produces strictly valid inputs.
from hypothesis import strategies as st


def _fmt(W, items):
    lines = ["%d %d" % (len(items), W)]
    for w, v in items:
        lines.append("%d %d" % (w, v))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 8\n3 30\n4 50\n5 60\n",
    "1 1000000000\n1000000000 10\n",
    "6 15\n6 5\n5 6\n6 4\n6 6\n3 5\n7 2\n",
    "1 1\n1 1\n",
    "2 1\n1 1000\n1 1000\n",
    _fmt(1000000000, [(1000000000 - i, 1000) for i in range(80)]),
    _fmt(5, [(5, 1), (1, 2), (2, 3), (3, 4)]),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    n = draw(st.integers(1, 30))
    if mode == 0:
        W = draw(st.integers(1, 30))
    elif mode == 1:
        W = draw(st.integers(1, 10**9))
    else:
        W = draw(st.sampled_from([1, 10**9, 10**6]))
    items = []
    for _ in range(n):
        w = draw(st.integers(1, W))
        v = draw(st.integers(1, 1000))
        items.append((w, v))
    return _fmt(W, items)


def inputs():
    return _gen()
