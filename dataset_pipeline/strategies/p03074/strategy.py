import hypothesis.strategies as st

EXAMPLES = [
    "5 1\n00010\n",
    "14 2\n11101010110011\n",
    "1 1\n1\n",
    "1 1\n0\n",
    "6 1\n000000\n",
    "8 100000\n01010101\n",
    "10 3\n1001001001\n",
    "200 5\n" + ("0110" * 50) + "\n",
    "200 1\n" + ("01" * 100) + "\n",
    "12 2\n001100011100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["random", "alt", "runs", "allzero", "allone", "biased"]))
    if mode == "random":
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    elif mode == "alt":
        start = draw(st.sampled_from("01"))
        other = "1" if start == "0" else "0"
        s = "".join(start if i % 2 == 0 else other for i in range(n))
    elif mode == "runs":
        parts = []
        c = draw(st.sampled_from("01"))
        total = 0
        while total < n:
            L = draw(st.integers(min_value=1, max_value=10))
            L = min(L, n - total)
            parts.append(c * L)
            total += L
            c = "1" if c == "0" else "0"
        s = "".join(parts)
    elif mode == "allzero":
        s = "0" * n
    elif mode == "allone":
        s = "1" * n
    else:
        p = draw(st.sampled_from(["0", "1"]))
        q = "1" if p == "0" else "0"
        s = "".join(draw(st.lists(st.sampled_from([p, p, p, q]), min_size=n, max_size=n)))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=n + 2),
        st.integers(min_value=1, max_value=100000),
    ))
    return f"{n} {k}\n{s}\n"


def inputs():
    return _gen()
