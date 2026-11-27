# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "2\n4 8\n",
    "3\n1 1 3\n",
    "3\n4 2 5\n",
    "4\n-100 -100 -100 -100\n",
    "1\n0\n",
    "1\n100\n",
    "2\n-100 100\n",
    "100\n" + " ".join(["100"] * 50 + ["-100"] * 50) + "\n",
    "100\n" + " ".join(str((i * 37) % 201 - 100) for i in range(100)) + "\n",
    "5\n-1 0 0 1 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100), st.just(100)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = draw(st.lists(st.integers(-100, 100), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.sampled_from([-100, 100]), min_size=n, max_size=n))
    elif mode == 2:
        c = draw(st.integers(-100, 100))
        vals = draw(st.lists(st.integers(max(-100, c - 3), min(100, c + 3)),
                             min_size=n, max_size=n))
    else:
        v = draw(st.integers(-100, 100))
        vals = [v] * n
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
