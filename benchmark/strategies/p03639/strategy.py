# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 10 100\n",
    "4\n1 2 3 4\n",
    "3\n1 4 1\n",
    "2\n1 1\n",
    "6\n2 7 1 8 2 8\n",
    "2\n2 2\n",
    "2\n4 4\n",
    "5\n1 4 1 4 1\n",
    "4\n1 4 1 1\n",
    "3\n1000000000 999999999 999999998\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=4))
    vals = []
    if mode == 0:
        weights = None
    else:
        weights = draw(st.lists(st.integers(0, 5), min_size=3, max_size=3))
        if sum(weights) == 0:
            weights = [1, 1, 1]
    for _ in range(n):
        if weights is None:
            v = draw(st.integers(1, 10**9))
        else:
            r = draw(st.integers(0, sum(weights) - 1))
            if r < weights[0]:
                v = 4 * draw(st.integers(1, 250000000))
            elif r < weights[0] + weights[1]:
                v = 4 * draw(st.integers(0, 249999999)) + 2
            else:
                v = 2 * draw(st.integers(0, 499999999)) + 1
        vals.append(v)
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
