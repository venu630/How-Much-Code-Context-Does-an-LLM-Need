# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n6 7 9 10 31\n",
    "3\n28 27 24\n",
    "1\n1\n",
    "1\n1000\n",
    "1\n2\n",
    "4\n1 3 5 999\n",
    "100\n" + " ".join(["30"] * 100) + "\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "6\n6 10 15 30 1000 4\n",
]

_safe = [x for x in range(1, 1001) if x % 2 == 1 or x % 3 == 0 or x % 5 == 0]
_bad = [x for x in range(1, 1001) if x % 2 == 0 and x % 3 != 0 and x % 5 != 0]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        elem = st.sampled_from(_safe)
    elif mode == 1:
        elem = st.one_of(st.sampled_from(_safe), st.sampled_from(_bad))
    else:
        elem = st.integers(min_value=1, max_value=1000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
