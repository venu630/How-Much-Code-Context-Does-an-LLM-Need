# MASK_UNREACHABLE
# Note: the reference program does `from fractions import gcd`, which raises
# ImportError on Python >= 3.9 regardless of input. These inputs are valid.
import math
from hypothesis import strategies as st

LIMIT = 10 ** 18


def _norm(t, a):
    g = math.gcd(t, a)
    return t // g, a // g


def _truncate(pairs):
    res = []
    x = y = 0
    for i, (t, a) in enumerate(pairs):
        if i == 0:
            nx, ny = t, a
        else:
            b = -(-x // t)
            c = -(-y // a)
            d = max(b, c)
            nx, ny = t * d, a * d
        if nx + ny > LIMIT:
            break
        x, y = nx, ny
        res.append((t, a))
    return res


def _fmt(pairs):
    return str(len(pairs)) + "\n" + "".join("%d %d\n" % p for p in pairs)


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        t = draw(st.integers(1, 10))
        a = draw(st.integers(1, 10))
    elif mode == 1:
        t = draw(st.integers(1, 1000))
        a = draw(st.integers(1, 1000))
    elif mode == 2:
        t = draw(st.integers(990, 1000))
        a = draw(st.integers(990, 1000))
    else:
        t = draw(st.sampled_from([1, 1000, 999, 2]))
        a = draw(st.sampled_from([1, 1000, 997, 3]))
    return _norm(t, a)


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    pairs = [draw(_pair()) for _ in range(n)]
    pairs = _truncate(pairs)
    return _fmt(pairs)


def inputs():
    return _gen()


EXAMPLES = [
    "3\n2 3\n1 1\n3 2\n",
    "4\n1 1\n1 1\n1 5\n1 100\n",
    "5\n3 10\n48 17\n31 199\n231 23\n3 2\n",
    "1\n1 1\n",
    "1\n1000 999\n",
    "2\n1 1000\n1000 1\n",
    _fmt([(1, 1)] * 200),
    _fmt(_truncate([(1, 1000) if i % 2 == 0 else (1000, 1) for i in range(20)])),
    _fmt(_truncate([(999, 1000) if i % 2 == 0 else (1000, 999) for i in range(200)])),
]
