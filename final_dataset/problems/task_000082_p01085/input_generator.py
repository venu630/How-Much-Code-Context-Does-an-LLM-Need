import hypothesis.strategies as st


@st.composite
def dataset(draw):
    m = draw(st.one_of(st.integers(3, 8), st.integers(3, 50), st.integers(3, 200)))
    nmin = draw(st.integers(1, m - 2))
    nmax = draw(st.integers(nmin + 1, m - 1))
    mode = draw(st.sampled_from(["zero_heavy", "small", "wide", "mixed"]))
    if mode == "zero_heavy":
        dstrat = st.sampled_from([0, 0, 0, 1, 2])
    elif mode == "small":
        dstrat = st.integers(0, 3)
    elif mode == "wide":
        dstrat = st.integers(0, 50)
    else:
        dstrat = st.one_of(st.just(0), st.integers(0, 3), st.integers(0, 50))
    d = draw(st.lists(dstrat, min_size=m - 1, max_size=m - 1))
    # Guarantee P[nmin-1] > P[nmax] (0-indexed).
    if sum(d[nmin - 1:nmax]) == 0:
        pos = draw(st.integers(nmin - 1, nmax - 1))
        d[pos] = draw(st.integers(1, 50))
    total = sum(d)
    base = draw(st.one_of(st.just(0), st.just(10000 - total), st.integers(0, 10000 - total)))
    vals = [base + total]
    for x in d:
        vals.append(vals[-1] - x)
    lines = ["%d %d %d" % (m, nmin, nmax)] + [str(v) for v in vals]
    return "\n".join(lines)


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 5))
    parts = [draw(dataset()) for _ in range(k)]
    return "\n".join(parts) + "\n0 0 0\n"


def inputs():
    return _inputs()


EXAMPLES = [
    "5 2 4\n100\n90\n82\n70\n65\n5 2 4\n100\n90\n80\n75\n65\n3 1 2\n5000\n4000\n3000\n4 2 3\n10000\n10000\n8000\n8000\n4 2 3\n10000\n10000\n10000\n8000\n5 2 3\n100\n80\n68\n60\n45\n0 0 0\n",
    "3 1 2\n1\n0\n0\n0 0 0\n",
    "3 1 2\n10000\n10000\n0\n0 0 0\n",
    "200 1 199\n" + "\n".join(str(10000 - 50 * i) for i in range(200)) + "\n0 0 0\n",
    "200 50 150\n" + "\n".join(str(10000 if i < 100 else 0) for i in range(200)) + "\n0 0 0\n",
    "6 1 5\n10\n9\n8\n7\n6\n5\n0 0 0\n",
    "4 1 3\n5\n5\n5\n4\n4 2 3\n3\n2\n1\n0\n0 0 0\n",
    "7 2 6\n100\n90\n80\n70\n60\n50\n40\n0 0 0\n",
]
