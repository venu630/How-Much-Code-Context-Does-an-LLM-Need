# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "BBW\n",
    "BWBWBW\n",
    "B\n",
    "W\n",
    "WB\n",
    "BW\n",
    "B" * 100 + "W" * 100 + "\n",
    "W" * 200 + "\n",
    "BW" * 100 + "\n",
    "W" * 50 + "B" * 50 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        s = draw(st.text(alphabet="BW", min_size=1, max_size=200))
    elif mode == 1:
        runs = draw(st.lists(st.integers(1, 20), min_size=1, max_size=20))
        c = draw(st.sampled_from("BW"))
        parts = []
        for r in runs:
            parts.append(c * r)
            c = "W" if c == "B" else "B"
        s = "".join(parts)[:200]
    elif mode == 2:
        a = draw(st.integers(0, 100))
        b = draw(st.integers(0, 100))
        if a + b == 0:
            a = 1
        s = "B" * a + "W" * b
    else:
        a = draw(st.integers(0, 100))
        b = draw(st.integers(0, 100))
        if a + b == 0:
            b = 1
        s = "W" * a + "B" * b
    if not s:
        s = "B"
    return s + "\n"


def inputs():
    return _gen()
