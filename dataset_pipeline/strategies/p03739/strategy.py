from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 -3 1 0\n",
    "5\n3 -6 4 -5 7\n",
    "6\n-1 4 3 2 -5 4\n",
    "2\n0 0\n",
    "2\n1000000000 -1000000000\n",
    "3\n-1000000000 -1000000000 -1000000000\n",
    "10\n0 0 0 0 0 0 0 0 0 0\n",
    "5\n1 1 1 1 1\n",
    "200\n" + " ".join(["1000000000", "-1000000000"] * 100) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        # small values: frequent zeros and sign failures
        a = draw(st.lists(st.integers(-3, 3), min_size=n, max_size=n))
    elif mode == 1:
        # full value range
        a = draw(st.lists(st.integers(-10**9, 10**9), min_size=n, max_size=n))
    elif mode == 2:
        # mostly alternating sequence with small perturbations
        start = draw(st.sampled_from([1, -1]))
        a = []
        s = 0
        for i in range(n):
            target = start * (1 if i % 2 == 0 else -1) * draw(st.integers(1, 5))
            d = target - s + draw(st.integers(-2, 2))
            d = max(-10**9, min(10**9, d))
            a.append(d)
            s += d
    else:
        # extreme values
        a = draw(st.lists(st.sampled_from([-10**9, 10**9, 0, 1, -1]),
                          min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
