from hypothesis import strategies as st

TOKENS = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

EXAMPLES = [
    "IV\nCCCCLXXXXVIIII\nCDXCIX\n",
    "I\n",
    "M\n",
    "M" * 100 + "\n",
    "MCMXCIX\nXL\nXC\nCD\nCM\nL\nD\nC\n",
    "MMMDCCCLXXXVIII\nMCMXLIV\nCMXCIX\n",
    ("MDCLXVI\n" * 50),
    "CMCDXCXLIXIV\nLLLDDDCCC\nV\nX\n",
]


@st.composite
def _numeral(draw):
    # bias toward tokens involving L, C, D, M
    weighted = st.one_of(
        st.integers(min_value=0, max_value=7),
        st.integers(min_value=0, max_value=12),
    )
    k = draw(st.integers(min_value=1, max_value=60))
    idxs = draw(st.lists(weighted, min_size=k, max_size=k))
    idxs.sort()
    toks = [TOKENS[i] for i in idxs]
    s = "".join(toks)
    while len(s) > 100:
        toks.pop()
        s = "".join(toks)
    if not s:
        s = "M"
    return s


@st.composite
def _input(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    lines = draw(st.lists(_numeral(), min_size=n, max_size=n))
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
