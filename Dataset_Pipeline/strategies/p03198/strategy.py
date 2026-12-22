# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"

EXAMPLES = [
    "4\n3 1 4 1\n",
    "5\n1 2 3 4 5\n",
    "8\n657312726 129662684 181537270 324043958 468214806 916875077 825989291 319670097\n",
    "1\n1\n",
    "2\n1000000000 1\n",
    "3\n5 5 5\n",
    _fmt([1000000000 - i for i in range(200)]),
    _fmt([1 if i % 2 else 1000000000 for i in range(200)]),
    "2\n1 1000000000\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 20), min_size=n, max_size=n))
    elif mode == 2:
        a = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)))
    elif mode == 3:
        a = sorted(draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n)), reverse=True)
    else:
        a = draw(st.lists(st.sampled_from([1, 2, 3, 10**9, 10**9 - 1, 500000000]), min_size=n, max_size=n))
    return _fmt(a)

def inputs():
    return _gen()
