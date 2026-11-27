# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2 1\n",
    "1 1 0\n",
    "100 100 0\n",
    "1 200000 0\n",
    "5 1 4\n",
    "5 1 0\n",
    "200000 200000 3\n",
    "1000 7 999\n",
    "2 2 1\n",
    "60522 114575 50\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        n = draw(st.integers(1, 12))
    elif mode == 1:
        n = draw(st.integers(1, 1500))
    else:
        n = draw(st.integers(1, 200000))
    m = draw(st.one_of(st.integers(1, 3), st.integers(1, 200000)))
    if n <= 1500:
        k = draw(st.integers(0, n - 1))
    else:
        # keep k small or near n-1 so comb stays cheap
        small = draw(st.integers(0, min(60, n - 1)))
        if draw(st.booleans()):
            k = small
        else:
            k = small  # near n-1 would still require k+1 iterations; keep small
    return f"{n} {m} {k}\n"


def inputs():
    return _gen()
