# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n2 2\n9 1\n",
    "3\n1 1\n0 8\n7 1\n",
    "1\n1 2\n",
    "1\n9 1000000000000000\n",
    "2\n9 1\n0 1\n",
    "4\n5 250000000000000\n0 250000000000000\n9 250000000000000\n1 250000000000000\n",
    "5\n1 1\n2 3\n1 10\n9 99\n8 1234567\n",
    "1\n1 10\n",
]


@st.composite
def _gen(draw):
    m = draw(st.integers(min_value=1, max_value=60))
    digits = [draw(st.integers(min_value=1, max_value=9))]
    for _ in range(m - 1):
        d = draw(st.integers(min_value=0, max_value=9).filter(lambda x, p=digits[-1]: x != p))
        digits.append(d)
    cap = 10 ** 15 // m
    big = draw(st.booleans())
    counts = []
    for i in range(m):
        if big:
            c = draw(st.integers(min_value=1, max_value=cap))
        else:
            c = draw(st.one_of(st.integers(min_value=1, max_value=30),
                               st.integers(min_value=1, max_value=min(cap, 10 ** 6))))
        counts.append(c)
    if m == 1 and counts[0] < 2:
        counts[0] = 2
    lines = [str(m)] + ["%d %d" % (d, c) for d, c in zip(digits, counts)]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
