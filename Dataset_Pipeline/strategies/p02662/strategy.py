import math
import string
import itertools
from hypothesis import strategies as st

# Note: reference crashes (IndexError) when N is a power of two, so those are avoided.


def _is_pow2(x):
    return x > 0 and (x & (x - 1)) == 0


def _fmt(n, s, A):
    return f"{n} {s}\n" + " ".join(map(str, A)) + "\n"


EXAMPLES = [
    "3 4\n2 2 4\n",
    "5 8\n9 9 9 9 9\n",
    "10 10\n3 1 4 1 5 9 2 6 5 3\n",
    "3 1\n1 1 1\n",
    "3 3000\n3000 3000 3000\n",
    "6 3000\n1 3000 2999 1500 1500 3000\n",
    _fmt(100, 150, [1] * 100),
    _fmt(150, 120, [(i * 7) % 120 + 1 for i in range(150)]),
    "7 5\n3000 3000 1 2 3 4 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(3, 12),
        st.integers(3, 150),
    ).filter(lambda x: not _is_pow2(x)))
    max_s = max(1, min(3000, 20000 // n))
    s = draw(st.one_of(
        st.integers(1, min(10, max_s)),
        st.integers(1, max_s),
        st.just(max_s),
    ))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        elem = st.integers(1, 3000)
    elif mode == 1:
        elem = st.integers(1, min(3000, max(1, s)))
    elif mode == 2:
        v = draw(st.integers(1, min(3000, max(1, s))))
        elem = st.just(v)
    elif mode == 3:
        elem = st.integers(1, min(3000, max(1, s // 3 + 1)))
    else:
        elem = st.one_of(st.integers(1, min(3000, s)), st.integers(1, 3000))
    A = draw(st.lists(elem, min_size=n, max_size=n))
    return _fmt(n, s, A)


def inputs():
    return _gen()
