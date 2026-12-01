# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n1 2 3 4 5\n",
    "4\n2 3 4 6\n",
    "1\n1\n",
    "1\n100000000\n",
    "3\n1 1 1\n",
    "6\n6 10 15 7 49 1\n",
    "8\n2 4 8 16 3 9 27 5\n",
    "5\n99999989 99999971 100000000 2 99999989\n",
    "200\n" + " ".join(str((i * 37) % 60 + 1) for i in range(200)) + "\n",
    "10\n30 42 70 105 11 13 17 1 2 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 30), min_size=n, max_size=n))
    elif mode == 1:
        primes = [2, 3, 5, 7, 11, 13]
        vals = []
        for _ in range(n):
            k = draw(st.integers(1, 3))
            v = 1
            for _ in range(k):
                v *= draw(st.sampled_from(primes))
            vals.append(v)
    elif mode == 2:
        vals = draw(st.lists(st.integers(1, 10**8), min_size=n, max_size=n))
    else:
        vals = draw(st.lists(
            st.one_of(st.integers(1, 100), st.integers(1, 10**8)),
            min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
