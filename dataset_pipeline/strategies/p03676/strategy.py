# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(arr):
    return f"{len(arr)-1}\n" + " ".join(map(str, arr)) + "\n"

EXAMPLES = [
    "3\n1 2 1 3\n",
    "1\n1 1\n",
    "32\n29 19 7 10 26 32 27 4 11 20 2 8 16 23 5 14 6 12 17 22 18 30 28 24 15 1 25 3 13 21 19 31 9\n",
    "2\n1 2 1\n",
    "2\n1 1 2\n",
    "5\n1 2 3 4 5 5\n",
    "5\n3 3 1 2 4 5\n",
    "200\n" + " ".join(map(str, list(range(1, 201)) + [1])) + "\n",
    "200\n" + " ".join(map(str, [100] + list(range(1, 201)))) + "\n",
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    perm = draw(st.permutations(list(range(1, n + 1))))
    perm = list(perm)
    d = draw(st.integers(1, n))
    pos = draw(st.integers(0, n))
    arr = perm[:pos] + [d] + perm[pos:]
    return _fmt(arr)

def inputs():
    return _gen()
