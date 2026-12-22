import hypothesis.strategies as st


EXAMPLES = [
    # samples
    "010\n",
    "100000000\n",
    "00001111\n",
    # length 1 (does not reach the region)
    "0\n",
    # length 2: equal and different
    "11\n",
    "01\n",
    # all-equal strings, even and odd length
    "0" * 200 + "\n",
    "1" * 199 + "\n",
    # alternating
    "01" * 100 + "\n",
    # long central run with mismatched ends
    "1" + "0" * 197 + "1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 5))
    if mode == 0:
        # small random string
        n = draw(st.integers(1, 10))
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    elif mode == 1:
        # larger random string
        n = draw(st.integers(2, 200))
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    else:
        # long run of one character centred in the string, random characters outside it
        n = draw(st.integers(2, 200))
        c = draw(st.sampled_from("01"))
        run = draw(st.integers(1, n))
        left = (n - run) // 2
        # occasionally shift the run off-centre by one position
        shift = draw(st.integers(-1, 1))
        left = max(0, min(n - run, left + shift))
        right = n - run - left
        lpart = "".join(draw(st.lists(st.sampled_from("01"), min_size=left, max_size=left)))
        rpart = "".join(draw(st.lists(st.sampled_from("01"), min_size=right, max_size=right)))
        s = lpart + c * run + rpart
    return s + "\n"


def inputs():
    return _gen()
