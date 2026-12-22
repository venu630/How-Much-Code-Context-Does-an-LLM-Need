# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3\n1 2\n",
    "2 5\n1 2\n2 4\n",
    "3 3\n1 2\n1 2\n1 2\n",
    "1 1000000000\n1 999999999\n",
    "4 10\n1 3\n3 5\n5 7\n7 9\n",
    "5 100\n10 20\n15 25\n20 30\n20 30\n50 60\n",
    "2 1000000000\n500000000 500000001\n1 999999999\n",
    "3 4\n1 3\n2 3\n1 2\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "mid", "big"]))
    if mode == "small":
        m = draw(st.integers(3, 8))
    elif mode == "mid":
        m = draw(st.integers(3, 200))
    else:
        m = draw(st.integers(3, 10**9))
    n = draw(st.integers(1, 200 if mode != "small" else 10))
    lines = []
    if mode == "big" and m > 50:
        pts = draw(st.lists(st.integers(1, m - 1), min_size=2, max_size=12, unique=True))
        pts.sort()
    else:
        pts = None
    for _ in range(n):
        if pts is not None and len(pts) >= 2 and draw(st.booleans()):
            i = draw(st.integers(0, len(pts) - 2))
            j = draw(st.integers(i + 1, len(pts) - 1))
            l, r = pts[i], pts[j]
        else:
            l = draw(st.integers(1, m - 2))
            r = draw(st.integers(l + 1, m - 1))
        lines.append(f"{l} {r}")
    return f"{n} {m}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
