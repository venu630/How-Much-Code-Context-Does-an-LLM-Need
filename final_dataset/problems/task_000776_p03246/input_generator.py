import hypothesis.strategies as st

EXAMPLES = [
    "4\n3 1 3 2\n",
    "6\n105 119 105 119 105 119\n",
    "4\n1 1 1 1\n",
    "2\n1 2\n",
    "2\n7 7\n",
    "2\n100000 1\n",
    "8\n1 2 1 2 3 2 1 4\n",
    "6\n5 5 5 6 7 5\n",
    "10\n1 1 2 1 1 1 2 1 1 3\n",
    "200\n" + " ".join(("100000" if i % 2 == 0 else "99999") if i % 7 else "3" for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=100))
    n = 2 * k
    kind = draw(st.sampled_from(["distinct", "distinct", "distinct", "same", "random", "allsame", "bigvals"]))
    pool_hi = draw(st.sampled_from([3, 5, 10, 100000]))
    small = st.integers(min_value=1, max_value=pool_hi)
    v = []
    if kind == "allsame":
        x = draw(st.integers(min_value=1, max_value=100000))
        v = [x] * n
    elif kind == "random":
        v = [draw(small) for _ in range(n)]
    elif kind == "bigvals":
        v = [draw(st.integers(min_value=1, max_value=100000)) for _ in range(n)]
    else:
        a = draw(st.integers(min_value=1, max_value=pool_hi if pool_hi > 1 else 2))
        if kind == "distinct":
            b = draw(st.integers(min_value=1, max_value=max(pool_hi, 2)).filter(lambda t: t != a))
        else:
            b = a
        noise = draw(st.sampled_from([0, 1, 2, 3]))
        for i in range(n):
            base = a if i % 2 == 0 else b
            if noise and draw(st.integers(min_value=0, max_value=9)) < noise:
                v.append(draw(small))
            else:
                v.append(base)
    return f"{n}\n" + " ".join(map(str, v)) + "\n"


def inputs():
    return _gen()
