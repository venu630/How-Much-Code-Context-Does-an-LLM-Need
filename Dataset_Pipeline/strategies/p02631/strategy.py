# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10 ** 9


def _fmt(arr):
    return f"{len(arr)}\n{' '.join(map(str, arr))}\n"


EXAMPLES = [
    "4\n20 11 9 24\n",
    "2\n0 0\n",
    "2\n1000000000 1000000000\n",
    "2\n0 1000000000\n",
    _fmt([MAXV] * 200),
    _fmt([0] * 200),
    _fmt([(i * 123456789) % (MAXV + 1) for i in range(200)]),
    "6\n1 2 3 4 5 6\n",
    "8\n536870912 536870911 0 1 1000000000 999999999 7 7\n",
]


@st.composite
def _gen(draw):
    half = draw(st.one_of(st.integers(1, 4), st.integers(1, 100)))
    n = 2 * half
    mode = draw(st.integers(0, 3))
    if mode == 0:
        arr = draw(st.lists(st.integers(0, MAXV), min_size=n, max_size=n))
    elif mode == 1:
        special = st.sampled_from([0, 1, MAXV, MAXV - 1, 2 ** 29, 2 ** 29 - 1])
        arr = draw(st.lists(st.one_of(special, st.integers(0, MAXV)), min_size=n, max_size=n))
    elif mode == 2:
        v = draw(st.integers(0, MAXV))
        arr = [v] * n
    else:
        # build from scarf values whose xor stays within bound
        xs = draw(st.lists(st.integers(0, 2 ** 29 - 1), min_size=n, max_size=n))
        tot = 0
        for x in xs:
            tot ^= x
        arr = [tot ^ x for x in xs]
    return _fmt(arr)


def inputs():
    return _gen()
