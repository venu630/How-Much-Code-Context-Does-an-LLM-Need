# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 4\n2 2 4\n",
    "5 8\n9 9 9 9 9\n",
    "10 10\n3 1 4 1 5 9 2 6 5 3\n",
    "1 1\n1\n",
    "1 3000\n3000\n",
    "2 3\n3 3\n",
    "2 5\n2 3\n",
    "2 4\n4 1\n",
    "2 7\n1 2\n",
    "12 3000\n3000 1 2999 1500 1500 3000 1000 2000 3000 7 2993 3000\n",
    "40 6\n1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        n = draw(st.integers(1, 40))
        vmax = 5
    elif mode == 1:
        n = draw(st.integers(1, 20))
        vmax = 30
    else:
        n = draw(st.integers(1, 12))
        vmax = 3000
    if n == 1 and draw(st.booleans()):
        n = 2
    a = draw(st.lists(st.integers(1, vmax), min_size=n, max_size=n))
    choice = draw(st.integers(0, 3))
    if choice == 0:
        s = draw(st.integers(1, 3000))
    elif choice == 1:
        s = draw(st.integers(1, min(3000, max(1, 3 * vmax))))
    elif choice == 2:
        i = draw(st.integers(0, n - 1))
        s = a[i]
    else:
        if n >= 2:
            i = draw(st.integers(0, n - 2))
            s = min(3000, a[i] + a[i + 1])
        else:
            s = a[0]
    s = max(1, min(3000, s))
    return f"{n} {s}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
