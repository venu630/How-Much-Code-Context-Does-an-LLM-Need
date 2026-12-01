from hypothesis import strategies as st

EXAMPLES = [
    "3 6\n1 4 3\n",
    "5 400\n3 1 4 1 5\n",
    "6 20\n10 4 3 10 25 2\n",
    "1 1\n1\n",
    "1 5000\n1\n",
    "2 3\n1 1\n",
    "4 10\n1000000000 999999999 5 5\n",
    "5 5000\n1 1 1 1 1\n",
    "8 5000\n4999 4998 2500 2500 1 2 3 1000000000\n",
    "10 100\n7 7 7 7 7 7 7 7 7 7\n",
    "40 3000\n" + " ".join(str((i * 37) % 2999 + 1) for i in range(40)) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "medium", "bigk", "mixed"]))
    if mode == "small":
        k = draw(st.integers(1, 30))
        n = draw(st.integers(1, 12))
    elif mode == "medium":
        k = draw(st.integers(1, 1000))
        n = draw(st.integers(1, 120))
    elif mode == "bigk":
        k = draw(st.integers(1000, 5000))
        n = draw(st.integers(1, 40))
    else:
        k = draw(st.integers(1, 2000))
        n = draw(st.integers(1, 60))

    small_val = st.integers(1, max(1, k - 1)) if k > 1 else st.just(1)
    anyval = st.one_of(
        small_val,
        small_val,
        small_val,
        st.integers(1, max(1, k)),
        st.integers(1, 10**9),
        st.integers(max(1, k - 3), k + 3),
    )
    a = draw(st.lists(anyval, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
