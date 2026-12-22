import hypothesis.strategies as st

EXAMPLES = [
    "5\n24 11 8 3 16\n",
    "4\n5 5 5 5\n",
    "10\n33 18 45 28 8 19 89 86 2 4\n",
    "1\n1\n",
    "1\n1000000\n",
    "3\n999983 720720 997\n",
    "2\n1 1\n",
    "6\n1 2 3 4 5 6\n",
    "8\n735134 999999 524288 531441 390625 823543 2 2\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        elem = st.integers(1, 10**6)
    elif mode == 1:
        elem = st.integers(1, 50)
    elif mode == 2:
        elem = st.one_of(
            st.integers(2, 10**6),
            st.sampled_from([999983, 720720, 524288, 531441, 997, 1000000, 999999, 983040, 1]),
        )
    else:
        elem = st.integers(1, 1000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    if n >= 2 and draw(st.booleans()):
        # insert duplicates
        k = draw(st.integers(1, n - 1))
        for _ in range(k):
            i = draw(st.integers(0, n - 1))
            j = draw(st.integers(0, n - 1))
            a[i] = a[j]
    return f"{n}\n{' '.join(map(str, a))}\n"

def inputs():
    return _gen()
