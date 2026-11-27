# MASK_UNREACHABLE
import hypothesis.strategies as st

MAXV = 10**9

EXAMPLES = [
    "3\n1 1 1\n13 5 7\n",
    "4\n1 2 3 4\n2 3 4 5\n",
    "5\n5 6 5 2 1\n9817 1108 6890 4343 8704\n",
    "3\n1 1 1\n1 1 1\n",
    "3\n1000000000 1000000000 1000000000\n1000000000 1000000000 1000000000\n",
    "4\n1 1 1 1\n1 3 1 1\n",
    "3\n1 1 1\n1 1 1000000000\n",
    "3\n5 5 5\n1 1 1\n",
    "100\n" + " ".join(["1"] * 100) + "\n" + " ".join(["1"] * 100) + "\n",
    "6\n1 2 1 2 1 2\n1 4 6 9 1 2\n",
]


@st.composite
def _gen(draw):
    size_mode = draw(st.integers(0, 9))
    if size_mode < 6:
        n = draw(st.integers(3, 8))
    elif size_mode < 9:
        n = draw(st.integers(3, 40))
    else:
        n = draw(st.integers(3, 100))

    small = draw(st.booleans())
    hi = 10 if small else draw(st.sampled_from([100, 10**4, MAXV]))
    a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))

    mode = draw(st.integers(0, 9))
    if mode < 6:
        b = list(a)
        ops = draw(st.lists(st.integers(0, n - 1), min_size=0, max_size=200))
        for i in ops:
            v = b[i - 1] + b[i] + b[(i + 1) % n]
            if v <= MAXV:
                b[i] = v
        if draw(st.integers(0, 4)) == 0:
            j = draw(st.integers(0, n - 1))
            delta = draw(st.integers(-3, 3))
            b[j] = min(MAXV, max(1, b[j] + delta))
    elif mode < 8:
        bhi = draw(st.sampled_from([20, 1000, MAXV]))
        b = draw(st.lists(st.integers(1, bhi), min_size=n, max_size=n))
    elif mode == 8:
        b = list(a)
    else:
        b = [min(MAXV, x + draw(st.integers(0, 50))) for x in a]

    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


def inputs():
    return _gen()
