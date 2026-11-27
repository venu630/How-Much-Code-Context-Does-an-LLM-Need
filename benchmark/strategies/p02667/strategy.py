import hypothesis.strategies as st

EXAMPLES = [
    "1101\n",
    "0111101101\n",
    "0\n",
    "1\n",
    "101\n",
    "1010101\n",
    "00100100\n",
    "11\n",
    "1001000111\n",
    "000\n",
    "1100110011\n",
    ("10" * 50 + "1001" * 25) + "\n",
]


@st.composite
def _structured(draw):
    parts = []
    lead = draw(st.integers(0, 5))
    parts.append("0" * lead)
    k = draw(st.integers(2, 8))
    for j in range(k):
        if j > 0:
            z = draw(st.one_of(st.integers(1, 4), st.integers(1, 15)))
            parts.append("0" * z)
        if draw(st.integers(0, 4)) == 0:
            ln = draw(st.integers(1, 6))
        else:
            ln = 2 * draw(st.integers(0, 4)) + 1
        parts.append("1" * ln)
    trail = draw(st.integers(0, 5))
    parts.append("0" * trail)
    s = "".join(parts)[:200]
    if not s:
        s = "1"
    return s + "\n"


@st.composite
def _random(draw):
    n = draw(st.integers(1, 200))
    s = draw(st.text(alphabet="01", min_size=n, max_size=n))
    return s + "\n"


def inputs():
    return st.one_of(_structured(), _structured(), _random())
