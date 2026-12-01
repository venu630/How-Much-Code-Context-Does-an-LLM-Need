import hypothesis.strategies as st


def _fmt(n, k, a, f):
    return "%d %d\n%s\n%s\n" % (n, k, " ".join(map(str, a)), " ".join(map(str, f)))


EXAMPLES = [
    "3 5\n4 2 1\n2 3 1\n",
    "3 8\n4 2 1\n2 3 1\n",
    "11 14\n3 1 4 1 5 9 2 6 5 3 5\n8 9 7 9 3 2 3 8 4 6 2\n",
    "1 0\n1\n1\n",
    "1 0\n1000000\n1000000\n",
    "1 1000000000000000000\n1000000\n1000000\n",
    _fmt(200, 0, [1000000] * 200, [1000000] * 200),
    _fmt(200, 199999999, [1000000] * 200, [1000000] * 200),
    _fmt(200, 12345, [(i * 7919) % 1000000 + 1 for i in range(200)],
         [(i * 104729) % 1000000 + 1 for i in range(200)]),
    "2 1\n1 1\n1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    vmode = draw(st.sampled_from(["small", "big", "mixed", "max"]))
    if vmode == "small":
        vs = st.integers(1, 10)
    elif vmode == "big":
        vs = st.integers(900000, 1000000)
    elif vmode == "max":
        vs = st.just(1000000)
    else:
        vs = st.integers(1, 1000000)
    a = draw(st.lists(vs, min_size=n, max_size=n))
    f = draw(st.lists(st.one_of(vs, st.integers(1, 1000000)), min_size=n, max_size=n))
    total = sum(a)
    kmode = draw(st.sampled_from(["zero", "small", "frac", "total", "near", "huge"]))
    if kmode == "zero":
        k = 0
    elif kmode == "small":
        k = draw(st.integers(0, 20))
    elif kmode == "frac":
        k = draw(st.integers(0, total))
    elif kmode == "total":
        k = total
    elif kmode == "near":
        k = max(0, total + draw(st.integers(-3, 3)))
    else:
        k = draw(st.integers(0, 10**18))
    return _fmt(n, k, a, f)


def inputs():
    return _gen()
