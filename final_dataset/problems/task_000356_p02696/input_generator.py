from hypothesis import strategies as st

EXAMPLES = [
    "5 7 4\n",
    "11 10 9\n",
    "1 1 1\n",
    "1000000 1000000000000 1000000000000\n",
    "1000000 1 1000000000000\n",
    "1 1000000000000 1\n",
    "999999 999999999989 999999999988\n",
    "3 7 100\n",
    "1000000 999999 1\n",
]

@st.composite
def _gen(draw):
    a = draw(st.one_of(st.integers(1, 10), st.integers(1, 10**6), st.just(10**6)))
    b = draw(st.one_of(st.integers(1, 20), st.integers(1, 10**12), st.just(10**12)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 10**12))
    elif mode == 1:
        n = draw(st.integers(1, 30))
    elif mode == 2:
        n = max(1, min(10**12, b - 1 + draw(st.integers(-2, 2))))
    else:
        n = draw(st.just(10**12))
    return f"{a} {b} {n}\n"

def inputs():
    return _gen()
