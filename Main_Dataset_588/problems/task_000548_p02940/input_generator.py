import hypothesis.strategies as st

EXAMPLES = [
    "3\nRRRGGGBBB\n",
    "5\nBBRGRRGRGGRBBGB\n",
    "1\nRGB\n",
    "1\nBGR\n",
    "1\nGRB\n",
    "2\nRGBRGB\n",
    "4\nBBBBGGGGRRRR\n",
    "60\n" + "GBR" * 30 + "BRG" * 30 + "\n",
    "66\n" + "R" * 66 + "B" * 66 + "G" * 66 + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=66))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        # Random permutation of a multiset with n of each color.
        chars = ["R"] * n + ["G"] * n + ["B"] * n
        perm = draw(st.permutations(chars))
        s = "".join(perm)
    elif mode == 1:
        # Concatenated blocks, each a permutation of "RGB".
        blocks = draw(st.lists(st.permutations(list("RGB")), min_size=n, max_size=n))
        s = "".join("".join(b) for b in blocks)
    elif mode == 2:
        # Three runs of a single color each.
        order = draw(st.permutations(list("RGB")))
        s = "".join(c * n for c in order)
    else:
        # Weighted greedy construction: pick a color at each step.
        cnt = {"R": n, "G": n, "B": n}
        out = []
        for _ in range(3 * n):
            avail = [c for c in "RGB" if cnt[c] > 0]
            c = draw(st.sampled_from(avail))
            cnt[c] -= 1
            out.append(c)
        s = "".join(out)
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
