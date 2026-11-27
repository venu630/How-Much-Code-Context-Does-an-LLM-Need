import hypothesis.strategies as st

MOD = 998244353

SAMPLE = """5 7
1 2 3 4 5
1 0 5
0 2 4 100 101
1 0 3
0 1 3 102 103
1 2 5
0 2 5 104 105
1 0 5
"""


def _val_c():
    return st.one_of(
        st.integers(0, 10),
        st.integers(0, MOD - 1),
        st.sampled_from([0, 1, MOD - 1, MOD - 2]),
    )


def _val_b():
    return st.one_of(
        st.integers(1, 10),
        st.integers(1, MOD - 1),
        st.sampled_from([1, 2, MOD - 1]),
    )


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 64), st.integers(1, 200)))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 120)))
    a = [draw(_val_c()) for _ in range(n)]
    p0 = draw(st.sampled_from([0.5, 0.7, 0.9, 1.0]))
    lines = [f"{n} {q}", " ".join(map(str, a))]
    for _ in range(q):
        # choose type
        t = 0 if draw(st.integers(0, 99)) < int(p0 * 100) else 1
        mode = draw(st.integers(0, 3))
        if mode == 0:
            l, r = 0, n
        elif mode == 1:
            l = draw(st.integers(0, n - 1))
            r = l + 1
        else:
            l = draw(st.integers(0, n - 1))
            r = draw(st.integers(l + 1, n))
        if t == 0:
            b = draw(_val_b())
            c = draw(_val_c())
            lines.append(f"0 {l} {r} {b} {c}")
        else:
            lines.append(f"1 {l} {r}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    SAMPLE,
    "1 1\n0\n1 0 1\n",
    "1 3\n5\n0 0 1 2 3\n0 0 1 998244352 998244352\n1 0 1\n",
    "2 4\n998244352 998244352\n0 0 2 998244352 998244352\n0 1 2 3 4\n0 0 1 5 6\n1 0 2\n",
    "8 6\n1 2 3 4 5 6 7 8\n0 1 7 2 1\n0 0 8 3 0\n0 3 5 1 1\n1 0 8\n1 2 6\n1 7 8\n",
    "7 5\n0 0 0 0 0 0 0\n0 0 7 1 1\n0 2 3 2 0\n0 1 6 1 5\n1 0 7\n1 3 4\n",
    "10 8\n1 1 1 1 1 1 1 1 1 1\n0 0 10 1 0\n0 0 5 2 3\n0 5 10 4 5\n0 3 8 6 7\n1 0 10\n0 0 10 998244352 0\n1 0 10\n1 4 6\n",
    "3 2\n1 2 3\n1 0 3\n1 1 2\n",
]
