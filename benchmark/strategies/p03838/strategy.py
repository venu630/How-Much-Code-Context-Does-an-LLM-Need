from hypothesis import strategies as st

LIM = 10**9

EXAMPLES = [
    "10 20\n",
    "10 -10\n",
    "-10 -20\n",
    "0 1\n",
    "1 0\n",
    "-1 0\n",
    "0 -1\n",
    "1000000000 -1000000000\n",
    "-1000000000 1000000000\n",
    "5 -3\n",
    "-3 5\n",
    "-5 3\n",
    "20 10\n",
    "-20 -10\n",
    "3 -5\n",
]


def _val():
    return st.one_of(
        st.integers(-LIM, LIM),
        st.integers(-20, 20),
        st.sampled_from([0, 1, -1, LIM, -LIM, LIM - 1, -LIM + 1]),
    )


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        x = draw(_val())
        y = draw(_val())
    elif mode == 1:
        # x and y have the same absolute value, possibly with opposite signs
        x = draw(_val())
        y = draw(st.sampled_from([-x, x + 1, x - 1, -x + 1, -x - 1]))
    elif mode == 2:
        # x and y are within a small distance of each other
        x = draw(_val())
        y = x + draw(st.integers(-5, 5))
    else:
        # zero together with a small value
        x = draw(st.sampled_from([0, draw(st.integers(-5, 5))]))
        y = draw(st.sampled_from([0, draw(st.integers(-5, 5))]))

    # Keep both values within the allowed range
    x = max(-LIM, min(LIM, x))
    y = max(-LIM, min(LIM, y))

    # x and y must differ
    if x == y:
        y = y + 1 if y < LIM else y - 1
    return f"{x} {y}\n"


def inputs():
    return _pair()
