# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "5\nMASHIKE\nRUMOI\nOBIRA\nHABORO\nHOROKANAI\n",
    "4\nZZ\nZZZ\nZ\nZZZZZZZZZZ\n",
    "5\nCHOKUDAI\nRNG\nMAKOTO\nAOKI\nRINGO\n",
    "1\nM\n",
    "3\nM\nA\nR\n",
    "5\nM\nA\nR\nC\nH\n",
    "6\nMA\nMB\nMC\nAA\nAB\nZZZZZZZZZZ\n",
    "10\nMMMMMMMMMM\nAAAAAAAAAA\nRRRRRRRRRR\nCCCCCCCCCC\nHHHHHHHHHH\nM\nA\nR\nC\nH\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    preferred = st.sampled_from("MARCH")
    first = st.one_of(preferred, preferred, st.sampled_from(string.ascii_uppercase))
    rest = st.text(alphabet=string.ascii_uppercase, min_size=0, max_size=9)
    name = st.builds(lambda a, b: a + b, first, rest)
    names = draw(st.lists(name, min_size=1, max_size=n, unique=True))
    return str(len(names)) + "\n" + "\n".join(names) + "\n"


def inputs():
    return _gen()
