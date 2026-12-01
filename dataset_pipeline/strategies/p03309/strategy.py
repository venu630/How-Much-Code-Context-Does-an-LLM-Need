# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n2 2 3 5 5\n",
    "9\n1 2 3 4 5 6 7 8 9\n",
    "6\n6 5 4 3 2 1\n",
    "7\n1 1 1 1 2 3 4\n",
    "1\n1\n",
    "1\n1000000000\n",
    "2\n1000000000 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n",
    "200\n" + " ".join(str(1 if i % 2 == 0 else 10**9) for i in range(200)) + "\n",
    "200\n" + " ".join(str(10**9 - i) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(min_value=1, max_value=10), min_size=n, max_size=n))
    elif mode == 2:
        b = draw(st.integers(min_value=0, max_value=10**9 - n))
        noise = draw(st.lists(st.integers(min_value=-3, max_value=3), min_size=n, max_size=n))
        a = [min(10**9, max(1, b + i + 1 + noise[i])) for i in range(n)]
    else:
        a = draw(st.lists(st.sampled_from([1, 10**9, 500000000]), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
