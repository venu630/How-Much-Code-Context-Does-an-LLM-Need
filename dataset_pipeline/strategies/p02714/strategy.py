import hypothesis.strategies as st

EXAMPLES = [
    "4\nRRGB\n",
    "39\nRBRBGRBGGBBRRGBBRRRBGGBRBGBRBGBRBBBGBBB\n",
    "1\nR\n",
    "2\nRG\n",
    "3\nRGB\n",
    "3\nBGR\n",
    "6\nRRRRRR\n",
    "200\n" + ("RGB" * 67)[:200] + "\n",
    "200\n" + ("RGBBGR" * 34)[:200] + "\n",
    "5\nRGBRG\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    if mode == 0:
        s = "".join(draw(st.lists(st.sampled_from("RGB"), min_size=n, max_size=n)))
    elif mode == 1:
        perm = draw(st.permutations("RGB"))
        s = "".join(perm[i % 3] for i in range(n))
    elif mode == 2:
        # periodic with random period block
        k = draw(st.integers(1, 6))
        block = draw(st.lists(st.sampled_from("RGB"), min_size=k, max_size=k))
        s = "".join(block[i % k] for i in range(n))
    else:
        # mostly random but with planted distinct evenly spaced triples
        s = draw(st.lists(st.sampled_from("RGB"), min_size=n, max_size=n))
        if n >= 3:
            for _ in range(draw(st.integers(1, 5))):
                d = draw(st.integers(1, (n - 1) // 2))
                i = draw(st.integers(0, n - 1 - 2 * d))
                perm = draw(st.permutations("RGB"))
                s[i], s[i + d], s[i + 2 * d] = perm[0], perm[1], perm[2]
        s = "".join(s)
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
