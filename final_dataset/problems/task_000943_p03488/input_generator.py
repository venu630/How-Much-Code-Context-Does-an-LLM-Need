import hypothesis.strategies as st


def _simulate(s, turns):
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    d = 0
    x = y = 0
    k = 0
    for c in s:
        if c == 'F':
            x += dirs[d][0]
            y += dirs[d][1]
        else:
            d = (d + (1 if turns[k] else 3)) % 4
            k += 1
    return x, y


EXAMPLES = [
    "FTFFTFFF\n4 2\n",
    "FTFFTFFF\n-2 -2\n",
    "FF\n1 0\n",
    "TF\n1 0\n",
    "FFTTFF\n0 0\n",
    "TTTT\n1 0\n",
    "T\n0 0\n",
    "F\n1 0\n",
    "F\n-1 1\n",
    "FTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFTFT\n0 0\n",
    "TFFFFFFFFFFTTFFFFFFFTFFFFFTFFTFFFFFFFFFFFFFFFFTTFFFFFFFFFFFFFFFFFFFFFFFFFTFFFFFFFFFFFFFFFFFFFFFFFFFFFF\n-7 33\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["mixed", "mostF", "mostT", "alt"]))
    if mode == "mixed":
        s = draw(st.lists(st.sampled_from("FT"), min_size=n, max_size=n))
    elif mode == "mostF":
        s = draw(st.lists(st.sampled_from("FFFFFT"), min_size=n, max_size=n))
    elif mode == "mostT":
        s = draw(st.lists(st.sampled_from("FTTTT"), min_size=n, max_size=n))
    else:
        s = ["F" if i % 2 == 0 else "T" for i in range(n)]
        if draw(st.booleans()):
            s = ["T" if c == "F" else "F" for c in s]
    s = "".join(s)
    if draw(st.booleans()) and n >= 1:
        # ensure at least one T somewhere
        if "T" not in s:
            p = draw(st.integers(min_value=0, max_value=n - 1))
            s = s[:p] + "T" + s[p + 1:]
    L = len(s)
    if draw(st.booleans()):
        cnt = s.count("T")
        turns = draw(st.lists(st.booleans(), min_size=cnt, max_size=cnt))
        x, y = _simulate(s, turns)
        if draw(st.integers(min_value=0, max_value=3)) == 0:
            x += draw(st.integers(min_value=-2, max_value=2))
            y += draw(st.integers(min_value=-2, max_value=2))
            x = max(-L, min(L, x))
            y = max(-L, min(L, y))
    else:
        x = draw(st.integers(min_value=-L, max_value=L))
        y = draw(st.integers(min_value=-L, max_value=L))
    return f"{s}\n{x} {y}\n"


def inputs():
    return _gen()
