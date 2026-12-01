import hypothesis.strategies as st


EXAMPLES = [
    "6 7\n0 1 3 1\n0 2 4 -2\n1 0 5\n1 0 1\n0 3 5 3\n1 3 4\n1 0 5\n",
    "1 1\n0 0 0 5\n",
    "1 3\n0 0 0 -1000\n1 0 0\n0 0 0 1000\n",
    "1 1\n1 0 0\n",
    "8 6\n0 0 7 1000\n1 0 7\n0 3 3 -1000\n1 2 4\n0 1 6 0\n1 0 7\n",
    "5 5\n0 0 4 -1000\n0 1 3 1000\n0 2 2 0\n1 0 4\n1 2 2\n",
    "200 4\n0 0 199 1000\n0 1 198 -1000\n1 0 199\n1 100 100\n",
    "7 6\n0 0 6 3\n0 6 6 -7\n0 0 0 9\n1 0 6\n1 6 6\n1 1 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 200), st.sampled_from([1, 2, 31, 32, 33, 64, 128, 200])))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    upd_prob = draw(st.sampled_from([0.3, 0.5, 0.7, 0.9]))
    xs = st.one_of(st.integers(-1000, 1000), st.sampled_from([-1000, 0, 1000, 1, -1]))
    lines = [f"{n} {q}"]
    has_update = False
    for i in range(q):
        is_upd = draw(st.integers(0, 99)) < int(upd_prob * 100)
        if i == 0 and draw(st.booleans()):
            is_upd = True
        s = draw(st.integers(0, n - 1))
        t = draw(st.one_of(st.integers(s, n - 1), st.just(s), st.just(n - 1)))
        if draw(st.integers(0, 9)) == 0:
            s, t = 0, n - 1
        if is_upd:
            has_update = True
            lines.append(f"0 {s} {t} {draw(xs)}")
        else:
            lines.append(f"1 {s} {t}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
