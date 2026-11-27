import hypothesis.strategies as st

EXAMPLES = [
    "2\n3 5 2\n4 5\n",
    "3\n5 6 3 8\n5 100 8\n",
    "2\n100 1 1\n1 100\n",
    "1\n1 1\n1\n",
    "1\n1000000000 1000000000\n1000000000\n",
    "1\n1 1\n1000000000\n",
    "4\n1 1 1 1 1\n5 5 5 5\n",
    "5\n10 1 10 1 10 1\n3 20 3 20 3\n",
    "3\n2 10 2 10\n5 5 5\n",
]


@st.composite
def inputs(draw):
    n = draw(st.integers(1, 150))
    mode = draw(st.sampled_from(["small", "big", "mixed", "edge"]))
    if mode == "small":
        val = st.integers(1, 10)
        A = [draw(val) for _ in range(n + 1)]
        B = [draw(val) for _ in range(n)]
    elif mode == "big":
        val = st.integers(1, 10**9)
        A = [draw(val) for _ in range(n + 1)]
        B = [draw(val) for _ in range(n)]
    elif mode == "edge":
        val = st.sampled_from([1, 2, 10**9 - 1, 10**9])
        A = [draw(val) for _ in range(n + 1)]
        B = [draw(val) for _ in range(n)]
    else:
        A = [draw(st.integers(1, 100)) for _ in range(n + 1)]
        B = []
        for i in range(n):
            kind = draw(st.integers(0, 3))
            if kind == 0:
                # A[i] >= B[i]
                B.append(draw(st.integers(1, A[i])))
            elif kind == 1:
                # overflow but next town has more
                B.append(A[i] + draw(st.integers(1, max(1, A[i + 1] - 1))))
            elif kind == 2:
                # overflow exceeds next town
                B.append(A[i] + A[i + 1] + draw(st.integers(0, 100)))
            else:
                B.append(draw(st.integers(1, 300)))
    return f"{n}\n{' '.join(map(str, A))}\n{' '.join(map(str, B))}\n"
