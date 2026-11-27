from hypothesis import strategies as st

MAXA = 10**18

EXAMPLES = [
    "3\n2\n1 2\n10\n2\n1 1\n10\n6\n2 3 4 5 6 7\n111000\n",
    "1\n1\n1\n0\n",
    "1\n1\n1000000000000000000\n1\n",
    "2\n3\n1 2 3\n001\n3\n1 2 3\n110\n",
    "1\n4\n5 5 5 5\n1111\n",
    "1\n4\n7 7 7 7\n0000\n",
    "1\n200\n" + " ".join(str(10**18 - i) for i in range(200)) + "\n" + ("01" * 100) + "\n",
    "1\n200\n" + " ".join(str((i % 7) + 1) for i in range(200)) + "\n" + ("1" * 200) + "\n",
]


@st.composite
def _case(draw):
    n = draw(st.integers(1, 30) | st.integers(1, 200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = st.integers(1, 7)
    elif mode == 1:
        vals = st.integers(1, 63)
    elif mode == 2:
        vals = st.integers(1, MAXA)
    else:
        vals = st.sampled_from([1, 2, 3, 4, 5, 6, 7, MAXA, MAXA - 1, 2**59])
    a = draw(st.lists(vals, min_size=n, max_size=n))
    smode = draw(st.integers(0, 3))
    if smode == 0:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    elif smode == 1:
        s = "1" * n
    elif smode == 2:
        s = "0" * n
    else:
        k = draw(st.integers(0, n))
        s = "1" * k + "0" * (n - k)
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), s)


@st.composite
def _all(draw):
    t = draw(st.integers(1, 5) | st.integers(1, 20))
    cases = []
    total = 0
    for _ in range(t):
        c = draw(_case())
        if total + len(c) > 18000 and cases:
            break
        cases.append(c)
        total += len(c)
    return str(len(cases)) + "\n" + "".join(cases)


def inputs():
    return _all()
