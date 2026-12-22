import hypothesis.strategies as st

EXAMPLES = [
    "5 3\n1 9\n1 7\n2 6\n2 5\n3 1\n",
    "7 4\n1 1\n2 1\n3 1\n4 6\n4 5\n4 5\n4 5\n",
    "6 5\n5 1000000000\n2 990000000\n3 980000000\n6 970000000\n6 960000000\n4 950000000\n",
    "1 1\n1 1\n",
    "3 3\n1 5\n1 5\n1 5\n",
    "4 2\n1 100\n1 99\n2 1\n3 1\n",
    "6 3\n1 10\n1 10\n1 10\n2 1\n3 1\n4 1\n",
    "5 5\n1 1000000000\n2 1000000000\n3 1000000000\n4 1000000000\n5 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=150))
    k = draw(st.integers(min_value=1, max_value=n))
    mode = draw(st.sampled_from(["few_kinds", "any", "skewed"]))
    if mode == "few_kinds":
        kinds = draw(st.integers(min_value=1, max_value=min(n, 5)))
    else:
        kinds = n
    dmode = draw(st.sampled_from(["small", "big", "mixed"]))
    lines = [f"{n} {k}"]
    for i in range(n):
        if mode == "skewed":
            # many high-value pieces of one kind, others low with diverse kinds
            if draw(st.booleans()):
                t = 1
                d = draw(st.integers(min_value=10**6, max_value=10**9))
            else:
                t = draw(st.integers(min_value=1, max_value=n))
                d = draw(st.integers(min_value=1, max_value=1000))
        else:
            t = draw(st.integers(min_value=1, max_value=kinds))
            if dmode == "small":
                d = draw(st.integers(min_value=1, max_value=10))
            elif dmode == "big":
                d = draw(st.integers(min_value=1, max_value=10**9))
            else:
                d = draw(st.one_of(st.integers(min_value=1, max_value=100),
                                   st.integers(min_value=10**9 - 100, max_value=10**9)))
        lines.append(f"{t} {d}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
