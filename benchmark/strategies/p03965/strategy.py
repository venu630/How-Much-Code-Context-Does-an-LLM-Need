# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "gpg\n",
    "ggppgggpgg\n",
    "g\n",
    "gp\n",
    "gg\n",
    "gpgpgpgpgpgpgpgp\n",
    "gggggggggggggggg\n",
    "ggggggggpppppppp\n",
    "gggpgpggpgpg\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=18))
    bits = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    gc = 0
    pc = 0
    out = []
    for b in bits:
        if b and pc + 1 <= gc:
            out.append("p")
            pc += 1
        else:
            out.append("g")
            gc += 1
    return "".join(out) + "\n"


def inputs():
    return _gen()
