import hypothesis.strategies as st


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    q = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "full", "same", "perm"]))
    if mode == "small":
        k = draw(st.integers(1, min(n, 4)))
        cs = draw(st.lists(st.integers(1, k), min_size=n, max_size=n))
    elif mode == "full":
        cs = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    elif mode == "same":
        v = draw(st.integers(1, n))
        cs = [v] * n
    else:
        cs = draw(st.permutations(list(range(1, n + 1))))
    qs = []
    for _ in range(q):
        kind = draw(st.sampled_from(["any", "point", "full", "prefix", "suffix"]))
        if kind == "point":
            l = draw(st.integers(1, n)); r = l
        elif kind == "full":
            l, r = 1, n
        elif kind == "prefix":
            l = 1; r = draw(st.integers(1, n))
        elif kind == "suffix":
            l = draw(st.integers(1, n)); r = n
        else:
            a = draw(st.integers(1, n)); b = draw(st.integers(1, n))
            l, r = min(a, b), max(a, b)
        qs.append(f"{l} {r}")
    return f"{n} {q}\n" + " ".join(map(str, cs)) + "\n" + "\n".join(qs) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "4 3\n1 2 1 3\n1 3\n2 4\n3 3\n",
    "10 10\n2 5 6 5 2 1 7 9 7 2\n5 5\n2 4\n6 7\n2 2\n7 8\n7 9\n1 8\n6 9\n8 10\n6 8\n",
    "1 1\n1\n1 1\n",
    "2 3\n2 2\n1 2\n1 1\n2 2\n",
    "5 4\n5 4 3 2 1\n1 5\n2 4\n5 5\n1 1\n",
    "8 5\n1 1 1 1 1 1 1 1\n1 8\n3 6\n8 8\n1 1\n2 7\n",
    "16 6\n1 2 3 4 1 2 3 4 5 6 7 8 16 15 14 13\n1 16\n1 8\n9 16\n4 13\n16 16\n2 15\n",
    "200 3\n" + " ".join(str(i % 7 + 1) for i in range(200)) + "\n1 200\n100 150\n200 200\n",
]
