import hypothesis.strategies as st

EXAMPLES = [
    "2 3 4\n100\n600\n400\n900\n1000\n150\n2000\n899\n799\n",
    "1 1 3\n1\n10000000000\n2\n9999999999\n5000000000\n",
    "1 1 1\n5\n10\n1\n",
    "1 1 1\n5\n10\n20\n",
    "1 1 1\n10\n5\n7\n",
    "2 2 5\n10\n30\n20\n40\n1\n15\n25\n35\n50\n",
    "3 1 4\n2\n4\n6\n10000000000\n1\n3\n5\n9999999999\n",
    "1 3 3\n9999999998\n1\n2\n3\n10000000000\n4\n9999999997\n",
]


@st.composite
def _gen(draw):
    A = draw(st.integers(1, 60))
    B = draw(st.integers(1, 60))
    Q = draw(st.integers(1, 60))
    n = A + B + Q
    mode = draw(st.sampled_from(["small", "medium", "large"]))
    if mode == "small":
        hi = n + draw(st.integers(0, 3 * n))
    elif mode == "medium":
        hi = draw(st.integers(n, 10**6))
    else:
        hi = 10**10
    lo = 1
    vals = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n, unique=True))
    S = sorted(vals[:A])
    T = sorted(vals[A:A + B])
    X = vals[A + B:]
    lines = ["%d %d %d" % (A, B, Q)]
    lines += [str(v) for v in S]
    lines += [str(v) for v in T]
    lines += [str(v) for v in X]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
