from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 4 2\n2\n1 1 -8\n2\n",
    "4\n1 -1000000000 1000000000\n1 -1000000000 1000000000\n1 -1000000000 1000000000\n2\n",
    "1\n1 0 0\n",
    "2\n1 1000000000 -1000000000\n2\n",
    "7\n1 5 0\n1 5 0\n1 5 0\n1 5 0\n1 5 0\n2\n2\n",
    "8\n1 3 1\n2\n1 -2 -1\n2\n1 7 5\n2\n1 0 0\n2\n",
    "6\n1 1000000000 1000000000\n1 -1000000000 -1000000000\n2\n1 0 0\n2\n2\n",
    "10\n1 1 1\n1 2 2\n1 3 3\n1 4 4\n1 5 5\n1 6 6\n1 7 7\n1 8 8\n1 9 9\n2\n",
]

BIG = 10**9


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "wide", "extreme", "dup"]))
    if mode == "small":
        a_st = st.integers(-10, 10)
    elif mode == "wide":
        a_st = st.integers(-BIG, BIG)
    elif mode == "extreme":
        a_st = st.sampled_from([-BIG, BIG, 0, -BIG + 1, BIG - 1])
    else:
        a_st = st.sampled_from([draw(st.integers(-BIG, BIG)), draw(st.integers(-5, 5))])
    b_st = st.one_of(st.integers(-BIG, BIG), st.integers(-10, 10),
                     st.sampled_from([-BIG, BIG]))
    q = draw(st.integers(1, 200))
    p_eval = draw(st.sampled_from([0.1, 0.3, 0.5, 0.7]))
    lines = []
    for i in range(q):
        if i == 0:
            is_eval = False
        else:
            is_eval = draw(st.integers(0, 99)) < int(p_eval * 100)
        if i == q - 1 and q > 1 and draw(st.booleans()):
            is_eval = True
        if is_eval:
            lines.append("2")
        else:
            lines.append("1 %d %d" % (draw(a_st), draw(b_st)))
    return str(q) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
