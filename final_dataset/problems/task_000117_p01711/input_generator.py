import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = (
    "00000000111111110000000011111111000000001111111100000000111111110000000011111111000000001111111100000000111111110000000111111111\n"
    "10000000111111110000000011111111000000001111111100000000111111110000000011111111000000001111111100000000111111110000000011111111\n"
    "01010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101\n"
    "#\n"
)

def _identity():
    return "".join(str((i >> 3) & 1) for i in range(128))

def _negation():
    return "".join(str(1 - ((i >> 3) & 1)) for i in range(128))

def _shift(bit):
    return "".join(str((i >> bit) & 1) for i in range(128))

def _noise_cancel():
    # white if all neighbors white, else unchanged
    res = []
    for i in range(128):
        nb = all((i >> j) & 1 for j in range(7) if j != 3)
        res.append("1" if nb else str((i >> 3) & 1))
    return "".join(res)

EXAMPLES = [
    SAMPLE,
    "0" * 128 + "\n#\n",
    "1" * 128 + "\n#\n",
    _identity() + "\n#\n",
    _negation() + "\n#\n",
    _shift(0) + "\n" + _noise_cancel() + "\n#\n",
    "01" * 64 + "\n" + "0" * 64 + "1" * 64 + "\n#\n",
]

def _thresh(t):
    return "".join("1" if bin(i).count("1") >= t else "0" for i in range(128))

@st.composite
def _filter(draw):
    kind = draw(st.integers(0, 6))
    if kind == 0:
        bits = draw(st.lists(st.sampled_from("01"), min_size=128, max_size=128))
        return "".join(bits)
    if kind == 1:
        return draw(st.sampled_from(["0" * 128, "1" * 128]))
    if kind == 2:
        base = list(draw(st.sampled_from([_identity(), _noise_cancel(), _negation()])))
        flips = draw(st.lists(st.integers(0, 127), max_size=5))
        for f in flips:
            base[f] = "1" if base[f] == "0" else "0"
        return "".join(base)
    if kind == 3:
        return _thresh(draw(st.integers(0, 8)))
    if kind == 4:
        return _shift(draw(st.integers(0, 6)))
    if kind == 5:
        # depends on center: identity except where specified
        p = draw(st.sampled_from([0.1, 0.5, 0.9]))
        bits = draw(st.lists(st.booleans(), min_size=128, max_size=128))
        idl = _identity()
        return "".join(idl[i] if bits[i] else ("1" if p > 0.5 else "0") for i in range(128))
    return draw(st.sampled_from([l for l in SAMPLE.split("\n") if len(l) == 128]))

@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 3))
    fs = [draw(_filter()) for _ in range(n)]
    return "\n".join(fs) + "\n#\n"

def inputs():
    return _inputs()
