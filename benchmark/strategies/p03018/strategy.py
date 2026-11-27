from hypothesis import strategies as st

EXAMPLES = [
    "ABCABC\n",
    "C\n",
    "ABCACCBABCBCAABCB\n",
    "A\n",
    "B\n",
    "AAAAABCBCBCBCBC\n",
    "ABC\n",
    "A" * 100 + "BC" * 100 + "\n",
    "ABCCBAABACBCABBC\n",
    "ABC" * 66 + "\n",
]

_chunks = st.sampled_from([
    "A", "B", "C", "ABC", "BC", "AABC", "AAABC", "BCBC", "AB", "CB", "BA", "CC", "BB", "AA",
])


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        s = draw(st.text(alphabet="ABC", min_size=1, max_size=200))
    elif mode == 1:
        s = draw(st.text(alphabet="ABC", min_size=1, max_size=6))
    else:
        parts = draw(st.lists(_chunks, min_size=1, max_size=60))
        s = "".join(parts)[:200]
        if not s:
            s = "A"
    return s + "\n"


def inputs():
    return _gen()
