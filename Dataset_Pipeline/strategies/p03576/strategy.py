# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 4\n1 4\n3 3\n6 2\n8 1\n",
    "4 2\n0 0\n1 1\n2 2\n3 3\n",
    "4 3\n-1000000000 -1000000000\n1000000000 1000000000\n-999999999 999999999\n999999999 -999999999\n",
    "2 2\n-1000000000 1000000000\n1000000000 -1000000000\n",
    "2 2\n0 1\n1 0\n",
    "5 2\n1 5\n2 4\n3 3\n4 2\n5 1\n",
    "30 15\n" + "".join(f"{i * 7 - 100} {(i * 13) % 31 - 15}\n" for i in range(30)),
    "30 30\n" + "".join(f"{i * 66666666 - 999999999} {(i * 17) % 30 * 66666666 - 999999999}\n" for i in range(30)),
    "10 2\n" + "".join(f"{i} {9 - i}\n" for i in range(10)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=20))
    k = draw(st.integers(min_value=2, max_value=n))
    mode = draw(st.sampled_from(["small", "big", "mid"]))
    if mode == "small":
        lo, hi = -max(n, 30), max(n, 30)
    elif mode == "big":
        lo, hi = -10**9, 10**9
    else:
        lo, hi = -1000, 1000
    xs = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n, unique=True))
    ys = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n, unique=True))
    lines = [f"{n} {k}"] + [f"{x} {y}" for x, y in zip(xs, ys)]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
