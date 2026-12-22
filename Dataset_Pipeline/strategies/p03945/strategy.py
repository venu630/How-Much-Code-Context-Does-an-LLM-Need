# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "BBBWW\n",
    "WWWWWW\n",
    "WBWBWBWBWB\n",
    "B\n",
    "W\n",
    "BW" * 100 + "\n",
    "B" * 200 + "\n",
    "BBBBBWWWWWBBBBBWWWWW\n",
    "WB\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        s = draw(st.text(alphabet="BW", min_size=1, max_size=200))
    elif mode == 1:
        runs = draw(st.lists(st.integers(1, 20), min_size=1, max_size=15))
        c = draw(st.sampled_from("BW"))
        parts = []
        for r in runs:
            parts.append(c * r)
            c = "W" if c == "B" else "B"
        s = "".join(parts)[:200]
    else:
        n = draw(st.integers(1, 200))
        c = draw(st.sampled_from("BW"))
        o = "W" if c == "B" else "B"
        s = "".join(c if i % 2 == 0 else o for i in range(n))
    return s + "\n"


def inputs():
    return _gen()
