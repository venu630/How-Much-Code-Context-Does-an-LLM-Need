# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "11 2\n",
    "1010101 10\n",
    "314159265 3\n",
    "1 2\n",
    "1 10\n",
    "1000000000 2\n",
    "1000000000 10\n",
    "999999999 10\n",
    "8 2\n",
    "7 2\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=2, max_value=10))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        n = draw(st.integers(min_value=1, max_value=10**9))
    elif mode == 1:
        n = draw(st.integers(min_value=1, max_value=100))
    else:
        pows = []
        p = 1
        while p <= 10**9:
            pows.append(p)
            p *= k
        base = draw(st.sampled_from(pows))
        delta = draw(st.sampled_from([-1, 0, 1]))
        n = min(max(base + delta, 1), 10**9)
    return f"{n} {k}\n"


def inputs():
    return _gen()
