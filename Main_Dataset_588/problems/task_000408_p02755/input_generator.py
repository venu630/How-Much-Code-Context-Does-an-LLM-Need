from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "8 10\n",
    "19 99\n",
    "1 1\n",
    "100 100\n",
    "1 100\n",
    "80 100\n",
    "7 9\n",
    "1 2\n",
    "3 3\n",
]


@st.composite
def _from_price(draw):
    p = draw(st.integers(min_value=13, max_value=1259))
    a = p * 8 // 100
    b = p // 10
    if a < 1 or b > 100 or a > b:
        a = draw(st.integers(min_value=1, max_value=100))
        b = draw(st.integers(min_value=a, max_value=100))
    return f"{a} {b}\n"


@st.composite
def _near(draw):
    a = draw(st.integers(min_value=1, max_value=100))
    d = draw(st.integers(min_value=0, max_value=25))
    b = min(100, a + d)
    return f"{a} {b}\n"


@st.composite
def _any(draw):
    a = draw(st.integers(min_value=1, max_value=100))
    b = draw(st.integers(min_value=a, max_value=100))
    return f"{a} {b}\n"


def inputs():
    return st.one_of(_from_price(), _near(), _any())
