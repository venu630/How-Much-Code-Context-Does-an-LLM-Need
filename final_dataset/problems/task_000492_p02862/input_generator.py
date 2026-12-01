import hypothesis.strategies as st

# Inputs with (X+Y)%3==0 crash the reference (UnboundLocalError on `facs`),
# so only (X+Y)%3 != 0 inputs are generated; they still execute lines 4, 13-14.

EXAMPLES = [
    "1 1\n",
    "2 2\n",
    "1 3\n",
    "1000000 1000000\n",
    "999999 1000000\n",
    "1 1000000\n",
    "1000000 2\n",
    "4 3\n",
    "500000 3\n",
]


@st.composite
def _pair(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        x = draw(st.integers(1, 10))
        y = draw(st.integers(1, 10))
    elif kind == 1:
        x = draw(st.integers(1, 10**6))
        y = draw(st.integers(1, 10**6))
    elif kind == 2:
        x = draw(st.integers(10**6 - 10, 10**6))
        y = draw(st.integers(10**6 - 10, 10**6))
    else:
        x = draw(st.integers(1, 10**6))
        y = draw(st.sampled_from([1, 2, 3, 10**6 - 1, 10**6]))
        if draw(st.booleans()):
            x, y = y, x
    if (x + y) % 3 == 0:
        if y < 10**6:
            y += 1
        else:
            y -= 1
    return f"{x} {y}\n"


def inputs():
    return _pair()
