import hypothesis.strategies as st

EXAMPLES = [
    "3\n0 1 1 2\n",
    "4\n0 0 1 0 2\n",
    "2\n0 3 1\n",
    "1\n1 1\n",
    "10\n0 0 1 1 2 3 5 8 13 21 34\n",
    "0\n1\n",
    "0\n5\n",
    "200\n" + " ".join(["0"] * 200 + ["1"]) + "\n",
    "30\n" + " ".join(["0"] * 30 + ["100000000"]) + "\n",
    "27\n" + " ".join(["0"] * 27 + ["100000000"]) + "\n",
    "1\n0 2\n",
    "5\n0 0 0 0 0 100000000\n",
]

MAXV = 10 ** 8


@st.composite
def feasible(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    big = draw(st.booleans())
    a = []
    cnt = 1
    for d in range(n):
        leaf = draw(st.integers(min_value=0, max_value=cnt - 1))
        internal = cnt - leaf
        hi = min(2 * internal, MAXV)
        if big:
            nxt = draw(st.one_of(st.just(hi), st.integers(min_value=1, max_value=hi)))
        else:
            nxt = draw(st.integers(min_value=1, max_value=min(hi, 50)))
        a.append(leaf)
        cnt = nxt
    a.append(cnt)
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


@st.composite
def arbitrary(draw):
    n = draw(st.integers(min_value=0, max_value=200))
    vmax = draw(st.sampled_from([2, 5, 100, MAXV]))
    a = draw(st.lists(st.integers(min_value=0, max_value=vmax), min_size=n, max_size=n))
    last = draw(st.integers(min_value=1, max_value=max(1, vmax)))
    a.append(last)
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


@st.composite
def perturbed(draw):
    s = draw(feasible())
    lines = s.split("\n")
    n = int(lines[0])
    a = list(map(int, lines[1].split()))
    idx = draw(st.integers(min_value=0, max_value=n))
    delta = draw(st.integers(min_value=-3, max_value=3))
    a[idx] = max(0, min(MAXV, a[idx] + delta))
    if a[n] < 1:
        a[n] = 1
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return st.one_of(feasible(), feasible(), arbitrary(), perturbed())
