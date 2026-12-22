import hypothesis.strategies as st

SAMPLE = """3 3
1 2 x+2
2 3 2x+1
3 1 x+1
2 0
3 2
1 2 x
2 3 2
4 3
1 2 x^3+2x^2+3x+4
2 3 x^2+2x+3
3 4 x+2
0 0
"""


def fmt_poly(terms):
    # terms: dict degree -> coef (coef >= 1)
    parts = []
    for d in sorted(terms.keys(), reverse=True):
        a = terms[d]
        if a <= 0:
            continue
        if d == 0:
            parts.append(str(a))
        elif d == 1:
            parts.append("x" if a == 1 else "%dx" % a)
        else:
            parts.append(("x^%d" % d) if a == 1 else ("%dx^%d" % (a, d)))
    return "+".join(parts)


EXAMPLES = [
    SAMPLE,
    "2 0\n0 0\n",
    "2 1\n1 2 1\n0 0\n",
    "2 2\n1 2 x^50\n2 1 100x^50+100x^49+100x+100\n0 0\n",
    "3 3\n1 2 x^10+x\n2 3 x^10\n1 3 5x^2+7\n0 0\n",
    "4 5\n1 2 x^2+x+1\n1 3 2x\n2 4 x^2\n3 4 3x+3\n2 3 x^5\n2 1\n1 2 x^12+x^11+x^10\n0 0\n",
    "5 3\n1 2 x\n2 3 x^2\n4 5 100\n0 0\n",
    "3 2\n1 2 x^45+2\n2 3 99x^44+x^3\n0 0\n",
]


@st.composite
def poly(draw):
    k = draw(st.integers(1, 6))
    deg = st.one_of(st.integers(0, 4), st.integers(0, 50), st.sampled_from([0, 1, 2, 10, 49, 50]))
    degs = draw(st.lists(deg, min_size=1, max_size=k, unique=True))
    coef = st.one_of(st.just(1), st.integers(1, 100), st.sampled_from([1, 2, 99, 100]))
    terms = {d: draw(coef) for d in degs}
    return fmt_poly(terms)


@st.composite
def dataset(draw):
    big = draw(st.integers(0, 4)) == 0
    if big:
        n = draw(st.integers(2, 50))
        m = draw(st.integers(0, 40))
    else:
        n = draw(st.integers(2, 10))
        m = draw(st.integers(0, 25))
    lines = ["%d %d" % (n, m)]
    for _ in range(m):
        u = draw(st.integers(1, n))
        v = draw(st.integers(1, n).filter(lambda x, u=u: x != u))
        lines.append("%d %d %s" % (u, v, draw(poly())))
    return "\n".join(lines)


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=3))
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _inputs()
