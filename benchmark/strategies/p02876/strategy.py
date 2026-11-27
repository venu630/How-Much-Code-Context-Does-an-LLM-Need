import hypothesis.strategies as st

def _fmt(beams):
    return str(len(beams)) + "\n" + "".join(f"{a} {b}\n" for a, b in beams)

EXAMPLES = [
    "2\n3 2\n1 2\n",
    "4\n1 5\n4 7\n2 1\n8 4\n",
    "3\n4 1\n5 2\n6 3\n",
    "10\n866111664 178537096\n705445072 318106937\n472381277 579910117\n353498483 865935868\n383133839 231371336\n378371075 681212831\n304570952 16537461\n955719384 267238505\n844917655 218662351\n550309930 62731178\n",
    "1\n1 1\n",
    "1\n1000000000 1\n",
    "3\n1 10\n1 10\n1 10\n",
    "5\n2 1\n1 100\n5 3\n3 50\n7 80\n",
    _fmt([(1, 1000000000)] * 100 + [(1000000000, 1)] * 100),
    _fmt([((i * 37) % 13 + 1, (i * 91) % 29 + 1) for i in range(150)]),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(2, 30), st.integers(2, 200)))
    bound = draw(st.sampled_from([3, 10, 1000, 10**6, 10**9]))
    fast_p = draw(st.integers(0, 10))
    beams = []
    for _ in range(n):
        r = draw(st.integers(0, 9))
        if r < fast_p:
            # fast for Ringo: A small, B large
            a = draw(st.integers(1, max(1, bound // 4)))
            b = draw(st.integers(a, bound))
        elif r < fast_p + (10 - fast_p) // 2:
            b = draw(st.integers(1, bound))
            a = draw(st.integers(b, bound))
        else:
            a = draw(st.integers(1, bound))
            b = draw(st.integers(1, bound))
        beams.append((a, b))
    return _fmt(beams)

def inputs():
    return _gen()
