# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**18

SAMPLE1 = """14
9 7 5 9
9 7 6 9
14 10 7 12
14 10 8 12
14 10 9 12
14 10 7 11
14 10 8 11
14 10 9 11
9 10 5 10
10 10 5 10
11 10 5 10
16 10 5 10
1000000000000000000 17 14 999999999999999985
1000000000000000000 17 15 999999999999999985
"""

def _sample2():
    import itertools
    lines = ["24"]
    for p in itertools.permutations([1, 2, 3, 4]):
        lines.append(" ".join(map(str, p)))
    return "\n".join(lines) + "\n"

EXAMPLES = [
    SAMPLE1,
    _sample2(),
    "1\n1 1 1 1\n",
    "1\n1000000000000000000 1000000000000000000 1000000000000000000 1000000000000000000\n",
    "1\n1000000000000000000 1 1 1\n",
    "1\n1 1000000000000000000 1 1000000000000000000\n",
    "3\n999999999999999989 999999999999999937 1 999999999999999877\n5 3 1 4\n100 7 50 7\n",
    "2\n1000000000000000000 999999999999999999 999999999999999998 999999999999999997\n7 7 7 7\n",
]

_val = st.one_of(
    st.integers(1, 30),
    st.integers(1, 10**6),
    st.integers(1, MAXV),
    st.integers(MAXV - 1000, MAXV),
)

@st.composite
def _query(draw):
    a = draw(_val)
    b = draw(_val)
    c = draw(_val)
    d = draw(_val)
    if draw(st.booleans()):
        # make interesting cases: B <= A, B <= D
        if b > a:
            a, b = b, a
        if b > d:
            b, d = d, b
    return f"{a} {b} {c} {d}"

@st.composite
def _input(draw):
    t = draw(st.integers(1, 30))
    qs = [draw(_query()) for _ in range(t)]
    return f"{t}\n" + "\n".join(qs) + "\n"

def inputs():
    return _input()
