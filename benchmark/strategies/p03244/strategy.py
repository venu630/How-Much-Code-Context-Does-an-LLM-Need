import hypothesis.strategies as st

EXAMPLES = [
    "4\n3 1 3 2\n",
    "6\n105 119 105 119 105 119\n",
    "4\n1 1 1 1\n",
    "2\n5 5\n",
    "2\n1 100000\n",
    "6\n1 1 1 1 1 2\n",
    "6\n1 1 1 1 2 3\n",
    "8\n7 7 3 7 7 4 7 7\n",
    "200\n" + " ".join(["100000"] * 200) + "\n",
    "200\n" + " ".join(str((i * 37) % 5 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(1, 100))
    n = 2 * k
    mode = draw(st.integers(0, 4))
    if mode == 0:
        # fully random
        hi = draw(st.sampled_from([3, 10, 100000]))
        v = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        # all equal
        x = draw(st.integers(1, 100000))
        v = [x] * n
    else:
        # shared dominant value with noise
        x = draw(st.integers(1, 100000))
        pool = draw(st.integers(1, 6))
        base = draw(st.integers(1, 100000 - pool))
        noise = draw(st.lists(st.integers(base, base + pool - 1), min_size=n, max_size=n))
        thr_odd = draw(st.integers(1, 4))
        thr_even = draw(st.integers(1, 4))
        flags = draw(st.lists(st.integers(0, 3), min_size=n, max_size=n))
        v = []
        for i in range(n):
            thr = thr_odd if i % 2 == 0 else thr_even
            if flags[i] < thr:
                v.append(x)
            else:
                v.append(noise[i])
        if mode == 4:
            # force all even-index (first) positions to x
            for i in range(0, n, 2):
                v[i] = x
    return f"{n}\n" + " ".join(map(str, v)) + "\n"


def inputs():
    return _gen()
