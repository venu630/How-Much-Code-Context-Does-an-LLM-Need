# MASK_UNREACHABLE
from hypothesis import strategies as st


@st.composite
def _valid_string(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    prefs = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    g = 0
    p = 0
    out = []
    for want_p in prefs:
        if want_p and p + 1 <= g:
            out.append("p")
            p += 1
        else:
            out.append("g")
            g += 1
    return "".join(out) + "\n"


def inputs():
    return _valid_string()


EXAMPLES = [
    "gpg\n",
    "ggppgggpgg\n",
    "g\n",
    "gp\n",
    "gg\n",
    "gpgpgpgpgp\n",
    "ggggggggggg\n",
    "gp" * 100 + "\n",
    "g" * 150 + "p" * 50 + "\n",
]
