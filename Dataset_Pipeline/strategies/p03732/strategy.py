# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 6\n2 1\n3 4\n4 10\n3 4\n",
    "4 6\n2 1\n3 7\n4 10\n3 6\n",
    "4 10\n1 100\n1 100\n1 100\n1 100\n",
    "4 1\n10 100\n10 100\n10 100\n10 100\n",
    "1 1\n1 1\n",
    "1 1\n2 10000000\n",
    "3 500\n1000000000 5\n1000000000 7\n999999999 3\n" if False else "3 500\n999999997 5\n1000000000 7\n999999999 3\n",
    "5 20\n4 10000000\n7 1\n5 9999999\n6 3\n4 10000000\n",
    "8 1000\n100 1\n101 2\n102 3\n103 4\n100 5\n101 6\n102 7\n103 8\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    W = draw(st.integers(1, 2000))
    mode = draw(st.sampled_from(["small", "fit", "big"]))
    if mode == "small":
        w1 = draw(st.integers(1, 10))
    elif mode == "fit":
        w1 = draw(st.integers(1, max(1, W // max(1, draw(st.integers(1, n))))))
    else:
        w1 = draw(st.integers(1, 10**9 - 3))
    vmax = draw(st.sampled_from([10, 1000, 10**7]))
    lines = [f"{n} {W}"]
    v1 = draw(st.integers(1, vmax))
    lines.append(f"{w1} {v1}")
    for _ in range(n - 1):
        w = w1 + draw(st.integers(0, 3))
        if w > 10**9:
            w = 10**9
        v = draw(st.integers(1, vmax))
        lines.append(f"{w} {v}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
