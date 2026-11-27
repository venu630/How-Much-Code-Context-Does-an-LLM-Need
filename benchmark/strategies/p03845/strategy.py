# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n2 1 4\n2\n1 1\n2 3\n",
    "5\n7 2 3 8 5\n3\n4 2\n1 7\n4 13\n",
    "1\n1\n1\n1 1\n",
    "1\n100000\n1\n1 100000\n",
    "100\n" + " ".join(["100000"] * 100) + "\n100\n" + "".join(f"{i} 1\n" for i in range(1, 101)),
    "100\n" + " ".join(["1"] * 100) + "\n100\n" + "".join("100 100000\n" for _ in range(100)),
    "4\n5 5 5 5\n3\n2 5\n2 5\n3 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    small = draw(st.booleans())
    hi = 10 if small else 100000
    t = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    m = draw(st.integers(1, 100))
    lines = [str(n), " ".join(map(str, t)), str(m)]
    for _ in range(m):
        p = draw(st.integers(1, n))
        x = draw(st.integers(1, hi))
        lines.append(f"{p} {x}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
