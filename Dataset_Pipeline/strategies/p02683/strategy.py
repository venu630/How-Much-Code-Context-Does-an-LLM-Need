# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3 10\n60 2 2 4\n70 8 7 9\n50 2 3 9\n",
    "3 3 10\n100 3 1 4\n100 1 5 9\n100 2 6 5\n",
    "8 5 22\n100 3 7 5 3 1\n164 4 5 2 7 8\n334 7 2 7 2 9\n234 4 7 2 8 2\n541 5 4 3 3 6\n235 4 8 6 9 7\n394 3 6 1 6 2\n872 8 4 3 7 2\n",
    "1 1 1\n1 1\n",
    "1 1 1\n1 0\n",
    "1 1 100000\n100000 100000\n",
    "12 12 100000\n" + "".join("100000 " + " ".join(["100000"] * 12) + "\n" for _ in range(12)),
    "12 12 100000\n" + "".join("1 " + " ".join(["10000"] * 12) + "\n" for _ in range(12)),
    "2 3 5\n10 5 5 0\n20 0 0 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 12))
    m = draw(st.integers(1, 12))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        x = draw(st.integers(1, 20))
        amax = 10
    elif mode == 1:
        x = draw(st.integers(1, 100000))
        amax = 100000
    else:
        x = draw(st.integers(1, 100))
        amax = 50
    cmax = draw(st.sampled_from([10, 1000, 100000]))
    lines = [f"{n} {m} {x}"]
    for _ in range(n):
        c = draw(st.integers(1, cmax))
        a = draw(st.lists(st.integers(0, amax), min_size=m, max_size=m))
        lines.append(" ".join(map(str, [c] + a)))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
