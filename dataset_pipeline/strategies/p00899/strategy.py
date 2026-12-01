import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\nFUKUOKA\nOKAYAMA\nYAMAGUCHI\n3\nFUKUOKA\nFUKUYAMA\nOKAYAMA\n2\nABCDE\nEDCBA\n4\nGA\nDEFG\nCDDE\nABCD\n2\nABCDE\nC\n14\nAAAAA\nBBBBB\nCCCCC\nDDDDD\nEEEEE\nFFFFF\nGGGGG\nHHHHH\nIIIII\nJJJJJ\nKKKKK\nLLLLL\nMMMMM\nNNNNN\n0\n",
    "1\nA\n0\n",
    "1\nABCDEFGHIJKLMNOPQRST\n0\n",
    "2\nA\nAA\n0\n",
    "3\nAB\nABAB\nBABA\n0\n",
    "14\nA\nAA\nAAA\nAAAA\nAAAAA\nAAAAAA\nAAAAAAA\nAAAAAAAA\nAAAAAAAAA\nAAAAAAAAAA\nAAAAAAAAAAA\nAAAAAAAAAAAA\nAAAAAAAAAAAAA\nAAAAAAAAAAAAAA\n0\n",
    "14\nABABABABABABABABABAB\nBABABABABABABABABABA\nABBA\nBAAB\nAABB\nBBAA\nABBB\nBBBA\nAAAB\nBAAA\nABAA\nAABA\nBABB\nBBAB\n0\n",
    "4\nXYZ\nYZX\nZXY\nY\n2\nQWERTYUIOPASDFGHJKLZ\nZXCVBNMQWERTYUIOPASD\n0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 14)))
    alpha = draw(st.sampled_from(["A", "AB", "ABC", "ABCD", string.ascii_uppercase[:8], string.ascii_uppercase]))
    names = []
    seen = set()
    attempts = 0
    while len(names) < n and attempts < 60:
        attempts += 1
        mode = draw(st.integers(0, 3)) if names else 0
        if mode == 0 or mode == 3:
            ln = draw(st.integers(1, 20))
            s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=ln, max_size=ln)))
        elif mode == 1:
            base = draw(st.sampled_from(names))
            i = draw(st.integers(0, len(base) - 1))
            j = draw(st.integers(i + 1, len(base)))
            s = base[i:j]
        else:
            # overlap-friendly: suffix of an existing name + random tail
            base = draw(st.sampled_from(names))
            k = draw(st.integers(1, len(base)))
            suf = base[-k:]
            tl = draw(st.integers(0, max(0, 20 - len(suf))))
            tail = "".join(draw(st.lists(st.sampled_from(alpha), min_size=tl, max_size=tl)))
            s = (suf + tail)[:20]
        if s and s not in seen and len(s) <= 20:
            seen.add(s)
            names.append(s)
    if not names:
        names = ["A"]
    return str(len(names)) + "\n" + "".join(x + "\n" for x in names)


@st.composite
def _input(draw):
    k = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0\n"


def inputs():
    return _input()
