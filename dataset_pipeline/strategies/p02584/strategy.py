# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6 2 4\n",
    "7 4 3\n",
    "10 1 2\n",
    "1000000000000000 1000000000000000 1000000000000000\n",
    "-1000000000000000 1 1\n",
    "0 1 1\n",
    "0 1000000000000000 1\n",
    "-999999999999999 1000000000000000 2\n",
    "5 3 1000000000000000\n",
]

LIM = 10**15


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        x = draw(st.integers(-20, 20))
        k = draw(st.integers(1, 20))
        d = draw(st.integers(1, 20))
    elif mode == 1:
        x = draw(st.integers(-LIM, LIM))
        k = draw(st.integers(1, LIM))
        d = draw(st.integers(1, LIM))
    elif mode == 2:
        d = draw(st.integers(1, 10**6))
        x = draw(st.integers(-LIM, LIM))
        need = abs(x) // d
        k = draw(st.integers(max(1, need - 3), min(LIM, need + 3)))
    else:
        x = draw(st.sampled_from([-LIM, LIM, 0, 1, -1, LIM - 1, -LIM + 1]))
        k = draw(st.sampled_from([1, 2, LIM, LIM - 1, 3]))
        d = draw(st.sampled_from([1, 2, LIM, LIM - 1, 3]))
    return f"{x} {k} {d}\n"


def inputs():
    return _gen()
