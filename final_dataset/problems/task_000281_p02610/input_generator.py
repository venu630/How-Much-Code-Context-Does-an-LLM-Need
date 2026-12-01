import hypothesis.strategies as st

SAMPLE = """3
2
1 5 10
2 15 5
3
2 93 78
1 71 59
3 57 96
19
19 23 16
5 90 13
12 85 70
19 67 78
12 16 60
18 48 28
5 4 24
12 97 97
4 57 87
19 91 74
18 100 76
7 86 46
9 100 57
3 76 73
6 84 93
1 6 84
11 75 94
19 15 3
12 11 34
"""


def _fmt(cases):
    out = [str(len(cases))]
    for c in cases:
        out.append(str(len(c)))
        for k, l, r in c:
            out.append(f"{k} {l} {r}")
    return "\n".join(out) + "\n"


EXAMPLES = [
    SAMPLE,
    "1\n1\n1 1 2\n",
    "1\n1\n1 5 5\n",
    "2\n3\n1 1 10\n1 2 10\n1 3 10\n3\n3 1 10\n3 2 10\n3 3 10\n",
    "1\n4\n2 1 100\n1 50 1\n3 1 90\n2 80 2\n",
    _fmt([[(1 + (i % 5), 1, 10**9) for i in range(5)]]),
    _fmt([[((i * 7) % 50 + 1, (i * 37) % 100 + 1, (i * 53) % 100 + 1) for i in range(50)]]),
    _fmt([[((i * 13) % 200 + 1, 10**9 - (i * 31) % 1000, 10**9 - (i * 17) % 1000) for i in range(200)]]),
    _fmt([[(1, 3, 1)], [(1, 1, 3)], [(1, 2, 2)], [(2, 1, 4), (1, 4, 1)]]),
]


@st.composite
def _case(draw, n):
    mode = draw(st.sampled_from(["rbig", "mixed", "small", "extreme"]))
    camels = []
    for _ in range(n):
        k = draw(st.one_of(st.integers(1, n), st.sampled_from([1, n])))
        if mode == "extreme":
            l = draw(st.sampled_from([1, 2, 10**9 - 1, 10**9]))
            r = draw(st.sampled_from([1, 2, 10**9 - 1, 10**9]))
        elif mode == "small":
            l = draw(st.integers(1, 10))
            r = draw(st.integers(1, 10))
        else:
            hi = draw(st.sampled_from([10, 100, 10**9]))
            a = draw(st.integers(1, hi))
            b = draw(st.integers(1, hi))
            if mode == "rbig":
                if draw(st.integers(0, 3)) > 0:
                    l, r = min(a, b), max(a, b)
                else:
                    l, r = a, b
            else:
                l, r = a, b
        camels.append((k, l, r))
    return camels


@st.composite
def _inputs(draw):
    t = draw(st.integers(1, 6))
    budget = 200
    cases = []
    for _ in range(t):
        if budget <= 0:
            break
        n = draw(st.integers(1, min(budget, draw(st.sampled_from([3, 8, 30, 200])))))
        budget -= n
        cases.append(draw(_case(n)))
    return _fmt(cases)


def inputs():
    return _inputs()
