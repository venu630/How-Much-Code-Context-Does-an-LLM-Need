# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 3\n2 3 1 4\n",
    "3 3\n1 2 3\n",
    "8 3\n7 3 1 8 4 6 2 5\n",
    "2 2\n2 1\n",
    "2 2\n1 2\n",
    "10 2\n2 3 4 5 1 6 7 8 9 10\n",
    "200 7\n" + " ".join(str(x) for x in list(range(2, 101)) + [1] + list(range(101, 201))) + "\n",
    "200 200\n" + " ".join(str(x) for x in range(200, 0, -1)) + "\n",
    "9 3\n2 3 4 5 6 7 8 9 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    k = draw(st.integers(2, n))
    perm = draw(st.permutations(list(range(2, n + 1))))
    mode = draw(st.integers(0, 3))
    if mode == 0 and k - 1 < n - k - 1:
        pos = draw(st.integers(k, n - k - 1))
    elif mode == 1:
        pos = draw(st.integers(0, min(k - 1, n - 1)))
    elif mode == 2:
        pos = draw(st.integers(max(0, n - k), n - 1))
    else:
        pos = draw(st.integers(0, n - 1))
    arr = list(perm)
    arr.insert(pos, 1)
    return f"{n} {k}\n" + " ".join(map(str, arr)) + "\n"


def inputs():
    return _gen()
