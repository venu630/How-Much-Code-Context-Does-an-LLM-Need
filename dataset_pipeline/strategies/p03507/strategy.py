from hypothesis import strategies as st

EXAMPLES = [
    "2 6\n20 10\n25 15\n",
    "3 9\n10 10\n10 10\n10 10\n",
    "1 1000000000\n1000000000000000000 1000000000\n",
    "1 1\n1 1\n",
    "1 1\n1000000000000000000 1\n",
    "2 1000000000\n1 1\n1 1000000000\n",
    "3 5\n1 1\n2 1\n3 1\n",
    "4 1000000000\n1000000000000000000 1000000000\n1000000000000000000 1000000000\n1 1000000000\n999999999999999999 999999999\n",
    "5 7\n5 2\n5 2\n6 3\n100 1\n1 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    k = draw(st.one_of(st.integers(1, 20), st.integers(1, 10**9), st.just(10**9)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        wmax, dmax = 50, 20
    elif mode == 1:
        wmax, dmax = 10**6, 10**4
    else:
        wmax, dmax = 10**18, 10**9
    w_st = st.one_of(st.integers(1, wmax), st.sampled_from([1, wmax]))
    d_st = st.one_of(st.integers(1, dmax), st.sampled_from([1, dmax]))
    lines = [f"{n} {k}"]
    for _ in range(n):
        lines.append(f"{draw(w_st)} {draw(d_st)}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
