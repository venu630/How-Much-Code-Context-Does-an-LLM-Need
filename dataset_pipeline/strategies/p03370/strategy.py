# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1000\n120\n100\n140\n",
    "4 360\n90\n90\n90\n90\n",
    "5 3000\n150\n130\n150\n130\n110\n",
    "2 2\n1\n1\n",
    "2 100000\n1\n1\n",
    "2 100000\n1000\n1000\n",
    "100 100000\n" + "1000\n" * 100,
    "100 100\n" + "1\n" * 100,
    "3 1001\n1000\n1\n0\n".replace("\n0\n", "\n") if False else "2 1001\n1000\n1\n",
]


def inputs():
    @st.composite
    def gen(draw):
        n = draw(st.integers(min_value=2, max_value=100))
        mode = draw(st.integers(0, 3))
        if mode == 0:
            ms = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
        elif mode == 1:
            v = draw(st.integers(1, 1000))
            ms = [v] * n
        else:
            ms = draw(st.lists(st.integers(1, 20), min_size=n, max_size=n))
        s = sum(ms)
        xmode = draw(st.integers(0, 3))
        if xmode == 0:
            x = s
        elif xmode == 1:
            x = min(100000, s + draw(st.integers(0, 50)))
        elif xmode == 2:
            x = 100000
        else:
            x = draw(st.integers(s, 100000))
        return f"{n} {x}\n" + "".join(f"{m}\n" for m in ms)

    return gen()
