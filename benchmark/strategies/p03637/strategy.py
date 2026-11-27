# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 10 100\n",
    "4\n1 2 3 4\n",
    "3\n1 4 1\n",
    "2\n1 1\n",
    "6\n2 7 1 8 2 8\n",
    "2\n1000000000 999999999\n",
    "5\n1 4 1 4 1\n",
    "4\n2 2 2 2\n",
    "200\n" + " ".join(["4"] * 100 + ["1"] * 100) + "\n",
    "200\n" + " ".join(["4"] * 99 + ["1"] * 101) + "\n",
]


@st.composite
def _gen(draw):
    c4 = draw(st.integers(0, 70))
    c2 = draw(st.integers(0, 70))
    c1 = draw(st.integers(0, 70))
    if c4 + c2 + c1 < 2:
        c1 = 2 - c4 - c2 + c1
    vals = []
    for _ in range(c4):
        vals.append(4 * draw(st.integers(1, 250000000)))
    for _ in range(c2):
        vals.append(4 * draw(st.integers(0, 249999999)) + 2)
    for _ in range(c1):
        vals.append(2 * draw(st.integers(0, 499999999)) + 1)
    perm = draw(st.permutations(list(range(len(vals)))))
    vals = [vals[i] for i in perm]
    return f"{len(vals)}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
