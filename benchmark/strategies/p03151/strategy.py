import hypothesis.strategies as st

EXAMPLES = [
    "3\n2 3 5\n3 4 1\n",
    "3\n2 3 3\n2 2 1\n",
    "3\n17 7 1\n25 6 14\n",
    "12\n757232153 372327760 440075441 195848680 354974235 458054863 463477172 740174259 615762794 632963102 529866931 64991604\n74164189 98239366 465611891 362739947 147060907 118867039 63189252 78303147 501410831 110823640 122948912 572905212\n",
    "1\n1\n1\n",
    "1\n1\n2\n",
    "2\n1 1000000000\n1000000000 1\n",
    "4\n5 5 5 5\n6 6 4 4\n",
    "5\n1000000000 1000000000 1000000000 1000000000 1000000000\n1 1 1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["small", "big", "feasible", "tight"]))

    if mode == "small":
        hi = 10
    else:
        hi = 10**9

    A = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    B = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))

    if mode in ("feasible", "tight"):
        sa = sum(A)
        sb = sum(B)
        # Lower B values until sum(B) <= sum(A).
        i = 0
        while sb > sa and i < n:
            red = min(B[i] - 1, sb - sa)
            B[i] -= red
            sb -= red
            i += 1
        if mode == "tight" and sb < sa:
            # Raise B values so that sum(B) == sum(A) exactly.
            diff = sa - sb
            for j in range(n):
                if diff == 0:
                    break
                add = min(10**9 - B[j], diff)
                B[j] += add
                diff -= add

    return f"{n}\n{' '.join(map(str, A))}\n{' '.join(map(str, B))}\n"


def inputs():
    return _gen()
