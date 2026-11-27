import hypothesis.strategies as st

EXAMPLES = [
    "0101 1\n",
    "01100110 2\n",
    "1101010010101101110111100011011111011000111101110101010010101010101 20\n",
    "0 0\n",
    "1 0\n",
    "1 1000000000\n",
    "0" * 300 + " 5\n",
    "0" * 150 + "1" * 20 + "0" * 130 + " 1000000000\n",
    "01" * 20 + " 7\n",
    "0001110011 0\n",
]

MAX_ONES = 40


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=120))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        bits = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    elif mode == 1:
        # runs-based
        bits = []
        cur = draw(st.booleans())
        while len(bits) < n:
            r = draw(st.integers(min_value=1, max_value=10))
            bits.extend([cur] * r)
            cur = not cur
        bits = bits[:n]
    elif mode == 2:
        # sparse ones
        bits = [draw(st.integers(0, 5)) == 0 for _ in range(n)]
    elif mode == 3:
        # dense ones
        bits = [draw(st.integers(0, 5)) != 0 for _ in range(n)]
    else:
        # zeros then ones pattern
        a = draw(st.integers(0, n))
        bits = [False] * a + [True] * (n - a)
    # limit number of ones
    cnt = 0
    out = []
    for b in bits:
        if b and cnt < MAX_ONES:
            out.append("1")
            cnt += 1
        else:
            out.append("0")
    # ensure region reachable often: if no ones, sometimes add one
    if cnt == 0 and draw(st.integers(0, 3)) != 0:
        pos = draw(st.integers(0, n - 1))
        out[pos] = "1"
    s = "".join(out)
    k = draw(st.one_of(
        st.integers(min_value=0, max_value=10),
        st.integers(min_value=0, max_value=2000),
        st.integers(min_value=0, max_value=10**9),
        st.sampled_from([0, 1, 10**9, 40000, 39999, n, n * n]),
    ))
    k = max(0, min(k, 10**9))
    return f"{s} {k}\n"


def inputs():
    return _gen()
