# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "9 3\n5 11\n8 4\n4 7\n",
    "6 6\n3 5\n6 11\n1 6\n4 7\n5 2\n2 5\n",
    "5 6\n1 1\n2 1\n3 1\n1 1\n5 1\n3 1\n",
    "10 10\n10 10\n9 20\n8 30\n7 40\n6 50\n5 60\n4 70\n3 80\n2 90\n1 100\n",
    "3 3\n1 1\n1 1\n1 1\n",
    "3 3\n3 1000000000000\n2 1000000000000\n1 1000000000000\n",
    "4 5\n4 999999999999\n1 3\n4 7\n2 1000000000000\n3 5\n",
    "200 3\n200 1000000000000\n100 999999999997\n1 1\n",
    "7 8\n7 3\n7 3\n7 3\n3 2\n5 9\n7 1\n2 4\n6 13\n",
]


@st.composite
def _gen(draw):
    N = draw(st.integers(3, 200))
    Q = draw(st.integers(3, 200))
    cap = min(10**12, 10**13 // Q)
    mode = draw(st.sampled_from(["ones", "small", "mixed", "big"]))
    amode = draw(st.sampled_from(["uniform", "large", "small", "edges"]))
    lines = [f"{N} {Q}"]
    for _ in range(Q):
        if amode == "uniform":
            a = draw(st.integers(1, N))
        elif amode == "large":
            a = draw(st.integers(max(1, N - 5), N))
        elif amode == "small":
            a = draw(st.integers(1, min(N, 5)))
        else:
            a = draw(st.sampled_from([1, 2, N - 1, N, draw(st.integers(1, N))]))
        if mode == "ones":
            b = 1
        elif mode == "small":
            b = draw(st.integers(1, 3 * N))
        elif mode == "mixed":
            b = draw(st.one_of(st.integers(1, 2 * N), st.integers(1, cap)))
        else:
            b = draw(st.one_of(st.just(cap), st.integers(cap // 2, cap)))
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
