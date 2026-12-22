from hypothesis import strategies as st

EXAMPLES = [
    "5 5\n0 1 0 0 1\n2 1 5\n1 3 4\n2 2 5\n1 1 3\n2 1 2\n",
    "1 1\n0\n2 1 1\n",
    "1 3\n1\n1 1 1\n2 1 1\n1 1 1\n",
    "2 4\n1 0\n2 1 2\n1 1 2\n2 1 2\n1 2 2\n",
    "3 1\n0 0 0\n1 1 3\n",
    "8 6\n1 1 1 1 0 0 0 0\n2 1 8\n1 1 8\n2 1 8\n1 3 6\n2 2 7\n2 4 4\n",
    "200 3\n" + " ".join(str(i % 2) for i in range(200)) + "\n2 1 200\n1 1 200\n2 1 200\n",
    "7 5\n1 0 1 0 1 0 1\n1 2 2\n2 1 7\n1 1 7\n2 1 7\n2 3 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    mode = draw(st.sampled_from(["rand", "zeros", "ones", "alt", "sparse", "dense"]))
    if mode == "rand":
        a = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    elif mode == "zeros":
        a = [0] * n
    elif mode == "ones":
        a = [1] * n
    elif mode == "alt":
        s = draw(st.integers(0, 1))
        a = [(i + s) % 2 for i in range(n)]
    elif mode == "sparse":
        a = draw(st.lists(st.sampled_from([0, 0, 0, 0, 1]), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.sampled_from([1, 1, 1, 1, 0]), min_size=n, max_size=n))
    p2 = draw(st.sampled_from([0.0, 0.3, 0.5, 0.8, 1.0]))
    lines = [f"{n} {q}", " ".join(map(str, a))]
    for _ in range(q):
        u = draw(st.integers(0, 99))
        t = 2 if u < p2 * 100 else 1
        kind = draw(st.integers(0, 4))
        if kind == 0:
            l, r = 1, n
        elif kind == 1:
            l = draw(st.integers(1, n))
            r = l
        else:
            l = draw(st.integers(1, n))
            r = draw(st.integers(l, n))
        lines.append(f"{t} {l} {r}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
