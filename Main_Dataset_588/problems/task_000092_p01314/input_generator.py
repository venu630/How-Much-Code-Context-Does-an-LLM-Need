from hypothesis import strategies as st

EXAMPLES = [
    "9\n500\n0\n",
    "1\n0\n",
    "2\n3\n4\n0\n",
    "1000\n0\n",
    "15\n16\n1000\n999\n0\n",
    "5\n5\n5\n0\n",
    "945\n512\n1\n7\n0\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=20)
    full = st.integers(min_value=1, max_value=1000)
    special = st.sampled_from([1, 2, 3, 4, 8, 9, 15, 64, 512, 945, 999, 1000])
    val = st.one_of(small, full, special)
    return st.lists(val, min_size=1, max_size=20).map(
        lambda xs: "".join(f"{x}\n" for x in xs) + "0\n"
    )
