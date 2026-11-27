# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "4 5\n4 2\n5 2\n2 1\n8 3\n",
    "2 20\n5 9\n4 10\n",
    "1 1\n1 1\n",
    "1 1\n1000 1000\n",
    "3 10000\n1000 1000\n1000 1000\n1000 1000\n",
    "5 3\n7 3\n7 3\n7 3\n1 1\n2 2\n",
    "30 10000\n" + "".join(f"{(i * 37) % 1000 + 1} {(i * 91) % 1000 + 1}\n" for i in range(30)),
    "100 500\n" + "".join(f"{(i * 13) % 1000 + 1} {(i * 7) % 100 + 1}\n" for i in range(100)),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 5))
        W = draw(st.integers(1, 30))
        wmax = draw(st.sampled_from([5, 30, 1000]))
    elif mode == 1:
        n = draw(st.integers(1, 100))
        W = draw(st.integers(1, 1000))
        wmax = draw(st.sampled_from([10, 100, 1000]))
    elif mode == 2:
        n = draw(st.integers(1, 20))
        W = draw(st.integers(1, 10000))
        wmax = 1000
    else:
        n = draw(st.integers(1, 100))
        W = draw(st.integers(1, 2000))
        wmax = draw(st.sampled_from([1, 2, 1000]))
    lines = [f"{n} {W}"]
    for _ in range(n):
        v = draw(st.integers(1, 1000))
        w = draw(st.integers(1, wmax))
        lines.append(f"{v} {w}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
