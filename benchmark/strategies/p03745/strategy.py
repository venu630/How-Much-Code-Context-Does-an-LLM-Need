# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n1 2 3 2 2 1\n",
    "9\n1 2 1 2 1 2 1 2 1\n",
    "7\n1 2 3 2 1 999999999 1000000000\n",
    "2\n1 1000000000\n",
    "2\n1000000000 1\n",
    "5\n3 3 3 3 4\n",
    "8\n5 5 4 4 6 6 2 2\n",
    "10\n1 2 3 4 5 6 7 8 9 10\n",
    "4\n1 3 2 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["small", "big", "zigzag", "runs"]))
    if mode == "small":
        hi = draw(st.integers(min_value=2, max_value=5))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == "big":
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == "zigzag":
        a = [1 + (i % 2) for i in range(n)]
    else:
        a = []
        cur = draw(st.integers(1, 1000))
        while len(a) < n:
            step = draw(st.integers(-3, 3))
            cur = max(1, min(10**9, cur + step))
            a.append(cur)
    if all(x == a[0] for x in a):
        a[-1] = a[0] + 1 if a[0] < 10**9 else a[0] - 1
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
