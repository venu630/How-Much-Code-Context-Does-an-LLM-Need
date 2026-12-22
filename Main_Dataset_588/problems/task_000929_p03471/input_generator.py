from hypothesis import strategies as st

EXAMPLES = [
    "9 45000\n",
    "20 196000\n",
    "1000 1234000\n",
    "1 1000\n",
    "1 10000\n",
    "1 5000\n",
    "2000 2000000\n",
    "200 2000000\n",
    "2000 1000\n",
    "1 2000000\n",
]

YMAX_K = 2000  # Y up to 2,000,000 to keep the O(Y^2) search fast


@st.composite
def _solvable(draw):
    x = draw(st.integers(0, 200))
    y = draw(st.integers(0, 200))
    z = draw(st.integers(0, 2000))
    if x + y + z == 0:
        z = 1
    if x + y + z > 2000:
        z = max(0, 2000 - x - y)
        if x + y + z == 0:
            z = 1
    total = 10 * x + 5 * y + z
    if total > YMAX_K:
        # scale down
        x = min(x, YMAX_K // 10)
        y = min(y, (YMAX_K - 10 * x) // 5)
        z = min(z, YMAX_K - 10 * x - 5 * y)
        if x + y + z == 0:
            z = 1
        total = 10 * x + 5 * y + z
    n = x + y + z
    return f"{n} {total * 1000}\n"


@st.composite
def _random(draw):
    n = draw(st.one_of(st.integers(1, 20), st.integers(1, 2000)))
    k = draw(st.one_of(st.integers(1, 50), st.integers(1, YMAX_K)))
    return f"{n} {k * 1000}\n"


def inputs():
    return st.one_of(_solvable(), _random())
