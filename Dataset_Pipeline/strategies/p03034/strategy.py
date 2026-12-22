# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(s):
    return f"{len(s)}\n" + " ".join(map(str, s)) + "\n"

EXAMPLES = [
    "5\n0 2 5 1 0\n",
    "6\n0 10 -7 -4 -13 0\n",
    "11\n0 -4 0 -99 31 14 -15 -39 43 18 0\n",
    "3\n0 0 0\n",
    "3\n0 1000000000 0\n",
    _fmt([0] + [10**9] * 198 + [0]),
    _fmt([0] + [-(10**9)] * 198 + [0]),
    _fmt([0] + [((i * 7919) % 2000001) - 1000000 for i in range(1, 149)] + [0]),
    "4\n0 -5 5 0\n",
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(3, 10), st.integers(3, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        v = st.integers(-10**9, 10**9)
    elif mode == 1:
        v = st.integers(-10, 10)
    elif mode == 2:
        v = st.sampled_from([-(10**9), 10**9, 0, 1, -1])
    else:
        v = st.integers(-10**9, -1)
    mid = draw(st.lists(v, min_size=n - 2, max_size=n - 2))
    return _fmt([0] + mid + [0])

def inputs():
    return _gen()
