from hypothesis import strategies as st

LIM = 10**10

EXAMPLES = [
    "5 3\n3 1 4\n1 5 9\n2 6 5\n3 5 8\n9 7 9\n",
    "5 3\n1 -2 3\n-4 5 -6\n7 -8 -9\n-10 11 -12\n13 -14 15\n",
    "10 5\n10 -80 21\n23 8 38\n-94 28 11\n-26 -2 18\n-69 72 79\n-26 -86 -54\n-72 -50 59\n21 65 -32\n40 -94 87\n-62 18 82\n",
    "3 2\n2000000000 -9000000000 4000000000\n7000000000 -5000000000 3000000000\n6000000000 -1000000000 8000000000\n",
    "1 0\n5 -3 2\n",
    "1 1\n-10000000000 -10000000000 -10000000000\n",
    "2 2\n0 0 0\n0 0 0\n",
    "3 3\n10000000000 -10000000000 10000000000\n-10000000000 10000000000 -10000000000\n1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    m = draw(st.one_of(st.integers(0, n), st.sampled_from([0, n, (n + 1) // 2])))
    mode = draw(st.sampled_from(["small", "big", "extreme", "mixed"]))
    if mode == "small":
        v = st.integers(-10, 10)
    elif mode == "big":
        v = st.integers(-LIM, LIM)
    elif mode == "extreme":
        v = st.sampled_from([-LIM, LIM, 0, -1, 1])
    else:
        v = st.one_of(st.integers(-100, 100), st.integers(-LIM, LIM))
    lines = [f"{n} {m}"]
    for _ in range(n):
        x, y, z = draw(v), draw(v), draw(v)
        lines.append(f"{x} {y} {z}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
