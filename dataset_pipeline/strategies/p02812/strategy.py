import string
from hypothesis import strategies as st

UP = string.ascii_uppercase
FIRST_OK = [c for c in UP if c not in "BC"]

EXAMPLES = [
    "10\nZABCDBABCQ\n",
    "19\nTHREEONEFOURONEFIVE\n",
    "33\nABCCABCBABCCABACBCBBABCBCBCBCABCB\n",
    "3\nABC\n",
    "3\nAAA\n",
    "48\n" + "ABC" * 16 + "\n",
    "50\n" + "ABC" * 16 + "AB\n",
    "6\nABABCC\n",
    "7\nAABBCCA\n",
    "50\n" + "Z" * 50 + "\n",
]


@st.composite
def _inputs(draw):
    n = draw(st.integers(min_value=3, max_value=50))
    letter = st.one_of(
        st.sampled_from("ABC"),
        st.sampled_from("ABC"),
        st.sampled_from(UP),
    )
    pieces = []
    total = 0
    while total < n:
        kind = draw(st.integers(min_value=0, max_value=3))
        if kind == 0:
            p = "ABC"
        elif kind == 1:
            p = draw(st.sampled_from(["AB", "ABAC", "AABC", "ABBC", "ACB", "BC", "CAB"]))
        else:
            p = draw(letter)
        pieces.append(p)
        total += len(p)
    s = list("".join(pieces)[:n])
    if s[0] in "BC":
        s[0] = draw(st.sampled_from(FIRST_OK))
    return f"{n}\n{''.join(s)}\n"


def inputs():
    return _inputs()
