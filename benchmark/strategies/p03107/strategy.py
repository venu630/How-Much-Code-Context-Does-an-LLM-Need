import hypothesis.strategies as st

EXAMPLES = [
    "0011\n",
    "11011010001011\n",
    "0\n",
    "1\n",
    "01\n",
    "1111111111\n",
    "01" * 100 + "\n",
    "0" * 100 + "1" * 100 + "\n",
    "1" * 150 + "0" * 3 + "\n",
    "10\n",
]


@st.composite
def _blocks(draw):
    k = draw(st.integers(1, 10))
    parts = []
    total = 0
    c = draw(st.sampled_from("01"))
    for _ in range(k):
        ln = draw(st.integers(1, 20))
        if total + ln > 200:
            break
        parts.append(c * ln)
        total += ln
        c = "1" if c == "0" else "0"
    if not parts:
        parts = ["0"]
    return "".join(parts)


@st.composite
def _structured(draw):
    kind = draw(st.integers(0, 2))
    n = draw(st.integers(1, 200))
    if kind == 0:
        c = draw(st.sampled_from("01"))
        return c * n
    if kind == 1:
        start = draw(st.integers(0, 1))
        return "".join(str((start + i) % 2) for i in range(n))
    a = draw(st.integers(0, n))
    c = draw(st.sampled_from(["01", "10"]))
    return c[0] * a + c[1] * (n - a)


def inputs():
    rand = st.text(alphabet="01", min_size=1, max_size=200)
    small = st.text(alphabet="01", min_size=1, max_size=6)
    s = st.one_of(rand, small, _blocks(), _structured())
    return s.map(lambda x: x + "\n")
