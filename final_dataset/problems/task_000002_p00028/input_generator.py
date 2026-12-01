import hypothesis.strategies as st

EXAMPLES = [
    "5\n6\n3\n5\n8\n7\n5\n3\n9\n7\n3\n4\n",
    "1\n",
    "100\n",
    "1\n2\n3\n4\n5\n",
    "7\n7\n7\n7\n",
    "".join(f"{(i % 100) + 1}\n" for i in range(100)),
    "".join("42\n" for _ in range(100)),
    "1\n100\n1\n100\n50\n",
    "".join(f"{(i * 37) % 10 + 1}\n" for i in range(99)),
]


@st.composite
def _seq(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # Values from a small pool, so many repeats and ties.
        pool = draw(st.lists(st.integers(1, 100), min_size=1, max_size=5))
        xs = draw(st.lists(st.sampled_from(pool), min_size=1, max_size=100))
    elif mode == 1:
        # Values drawn from the full range.
        xs = draw(st.lists(st.integers(1, 100), min_size=1, max_size=100))
    elif mode == 2:
        # Distinct values, so every value is a mode.
        xs = draw(st.lists(st.integers(1, 100), min_size=1, max_size=100, unique=True))
    else:
        # Several values repeated the same number of times, then shuffled: deliberate ties.
        k = draw(st.integers(1, 10))
        vals = draw(st.lists(st.integers(1, 100), min_size=1, max_size=k, unique=True))
        reps = draw(st.integers(1, 100 // len(vals)))
        xs = [v for v in vals for _ in range(reps)]
        xs = draw(st.permutations(xs))
    return "".join(f"{x}\n" for x in xs)


def inputs():
    return _seq()
