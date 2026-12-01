# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "39 14\n",
    "1 0\n",
    "1 1\n",
    "2 4\n",
    "50 0\n",
    "50 300\n",
    "10 100\n",
    "7 49\n",
    "5 3\n",
]


def _kmax(n):
    pairs = n * (n + 1) // 2
    cap = 400000 // pairs
    return max(0, min(n * n, cap))


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        n = draw(st.integers(1, 8))
    else:
        n = draw(st.integers(1, 50))
    km = _kmax(n)
    choice = draw(st.integers(0, 3))
    if choice == 0:
        k = draw(st.sampled_from([0, km, min(km, 2), km - (km % 2)]))
    elif choice == 1:
        k = 2 * draw(st.integers(0, km // 2))
    else:
        k = draw(st.integers(0, km))
    return f"{n} {k}\n"


def inputs():
    return _gen()
