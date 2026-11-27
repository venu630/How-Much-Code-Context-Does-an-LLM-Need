# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 8\n4 2\n5 2\n2 1\n8 3\n",
    "2 20\n5 9\n4 10\n",
    "3 9\n2 1\n3 1\n5 2\n",
    "1 1\n1 1\n",
    "1 1\n1000 1000\n",
    "2 10000\n1000 1\n999 1000\n",
    "3 10000\n7 1000\n13 999\n1 1\n",
    "5 999\n1000 1000\n1 1000\n5 999\n5 999\n3 500\n",
    "1 10000\n1000 1000\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        W = draw(st.integers(1, 30))
        N = draw(st.integers(1, 10))
        maxw = draw(st.sampled_from([5, 30, 1000]))
    elif mode == 1:
        W = draw(st.integers(1, 3000))
        N = draw(st.integers(1, 100))
        maxw = draw(st.sampled_from([10, 100, 1000]))
    elif mode == 2:
        W = draw(st.integers(5000, 10000))
        N = draw(st.integers(1, 20))
        maxw = 1000
    else:
        W = draw(st.integers(1, 1000))
        N = draw(st.integers(1, 100))
        maxw = draw(st.sampled_from([1, 2, 1000]))
    # keep N*W moderate
    while N * W > 300000 and N > 1:
        N //= 2
    lines = [f"{N} {W}"]
    for _ in range(N):
        v = draw(st.integers(1, 1000))
        w = draw(st.integers(1, maxw))
        lines.append(f"{v} {w}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
