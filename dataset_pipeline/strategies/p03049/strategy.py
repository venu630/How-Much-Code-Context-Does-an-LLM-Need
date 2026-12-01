# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\nABCA\nXBAZ\nBAD\n",
    "9\nBEWPVCRWH\nZZNQYIJX\nBAVREA\nPA\nHJMYITEOX\nBCJHMRMNK\nBP\nQVFABZ\nPRGKSPUNA\n",
    "7\nRABYBBE\nJOZ\nBMHQUVA\nBPA\nISU\nMCMABAOBHZ\nSZMEHMA\n",
    "1\nAB\n",
    "1\nBA\n",
    "3\nBA\nBA\nBA\n",
    "4\nBA\nBA\nXA\nBX\n",
    "2\nZZ\nYY\n",
    "5\nABABABABAB\nBABABABABA\nAAAAAAAAAA\nBBBBBBBBBB\nCA\n",
    "3\nXA\nXA\nBX\n",
]


@st.composite
def _string(draw):
    length = draw(st.integers(min_value=2, max_value=10))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        alphabet = st.sampled_from("AB")
    elif mode == 1:
        alphabet = st.sampled_from("ABC")
    else:
        alphabet = st.sampled_from("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    return "".join(draw(alphabet) for _ in range(length))


@st.composite
def _inputs(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=5),
        st.integers(min_value=1, max_value=200),
    ))
    strs = [draw(_string()) for _ in range(n)]
    return str(n) + "\n" + "\n".join(strs) + "\n"


def inputs():
    return _inputs()
