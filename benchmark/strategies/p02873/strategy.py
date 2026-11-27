from hypothesis import strategies as st

EXAMPLES = [
    "<>>\n",
    "<>>><<><<<<<>>><\n",
    "<\n",
    ">\n",
    "<<<<<>>\n",
    ">>>>>>\n",
    "<<<<<<<<<<>>>\n",
    "<<>>>>><<<>\n",
    "<" * 100 + ">" * 100 + "\n",
    "><" * 100 + "\n",
]


@st.composite
def _runs(draw):
    k = draw(st.integers(min_value=1, max_value=20))
    first = draw(st.sampled_from("<>"))
    parts = []
    c = first
    total = 0
    for _ in range(k):
        L = draw(st.integers(min_value=1, max_value=15))
        if total + L > 200:
            L = max(1, 200 - total)
        parts.append(c * L)
        total += L
        c = "<" if c == ">" else ">"
        if total >= 200:
            break
    return "".join(parts) + "\n"


@st.composite
def _plain(draw):
    s = draw(st.text(alphabet="<>", min_size=1, max_size=200))
    return s + "\n"


def inputs():
    return st.one_of(_runs(), _plain())
