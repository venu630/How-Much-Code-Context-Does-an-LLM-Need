# MASK_UNREACHABLE
from hypothesis import strategies as st

MULTS = ["12114", "14133", "16152", "18171"]

EXAMPLES = [
    "1817181712114\n",
    "14282668646\n",
    "2119\n",
    "1\n",
    "9\n",
    "1" * 200 + "\n",
    ("18171" * 40) + "\n",
    "12114141331615218171\n",
    ("123456789" * 22) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        s = draw(st.text(alphabet="123456789", min_size=1, max_size=200))
    elif mode == 1:
        s = draw(st.text(alphabet="123456789", min_size=1, max_size=10))
    elif mode == 2:
        parts = draw(st.lists(
            st.one_of(st.sampled_from(MULTS),
                      st.text(alphabet="123456789", min_size=1, max_size=6)),
            min_size=1, max_size=30))
        s = "".join(parts)[:200]
    else:
        d = draw(st.sampled_from("123456789"))
        n = draw(st.integers(1, 200))
        s = d * n
    if not s:
        s = "1"
    return s + "\n"


def inputs():
    return _gen()
