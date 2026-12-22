# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(lst):
    return f"{len(lst)}\n{' '.join(lst)}\n"

EXAMPLES = [
    "6\nG W Y P Y W\n",
    "9\nG W W G P W P G G\n",
    "8\nP Y W G Y W Y Y\n",
    "3\nP W G\n",
    "4\nY G W P\n",
    _fmt(["P", "W", "G"] + ["Y"] * 97),
    _fmt(["G", "W"] + ["P"] * 98),
    _fmt((["P", "W", "G", "Y"] * 25)),
]

@st.composite
def _gen(draw):
    four = draw(st.booleans())
    alphabet = ["P", "W", "G", "Y"] if four else ["P", "W", "G"]
    extra = draw(st.lists(st.sampled_from(alphabet), min_size=0, max_size=97))
    base = ["P", "W", "G"] + (["Y"] if four and draw(st.booleans()) else [])
    lst = base + extra
    lst = lst[:100]
    perm = draw(st.permutations(lst))
    return _fmt(list(perm))

def inputs():
    return _gen()
