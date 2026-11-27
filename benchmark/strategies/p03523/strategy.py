# MASK_UNREACHABLE
# Lines 105-119 are inside Dijkstra(), which main() never calls, so no valid input can reach them.
# Note: the reference program calls s.index("KIH"), which raises ValueError when "KIH" is
# missing. Every input below therefore contains the substring "KIH".
from hypothesis import strategies as st
import string

EXAMPLES = [
    "KIHBR\n",
    "AKIHABARA\n",
    "KIH\n",
    "AKIHBAARA\n",
    "KIHABARA\n",
    "AAKIHBR\n",
    "KIHBRAA\n",
    "AKIHABAR\n",
    "KIHBRZ\n",
    "KIH" + "A" * 47 + "\n",
]

_letters = "AKIHBR" * 4 + string.ascii_uppercase


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # Variant of AKIHABARA built by deleting a random subset of the optional A's.
        base = "AKIHABARA"
        opt = [0, 4, 6, 8]
        keep = [draw(st.booleans()) for _ in opt]
        s = "".join(
            c for i, c in enumerate(base)
            if i not in opt or keep[opt.index(i)]
        )
        # Optionally insert extra A's (or other letters) after the "KIH" block.
        if draw(st.booleans()):
            pos = draw(st.integers(s.index("KIH") + 3, len(s)))
            ins = draw(st.text(alphabet="AABR", min_size=1, max_size=3))
            s = s[:pos] + ins + s[pos:]
        return s + "\n"
    total_extra = draw(st.integers(0, 47))
    pre_len = draw(st.integers(0, total_extra))
    alpha = "AAAABRKIH" if mode == 1 else _letters
    pre = draw(st.text(alphabet=alpha, min_size=pre_len, max_size=pre_len))
    suf_len = total_extra - pre_len
    suf = draw(st.text(alphabet=alpha, min_size=suf_len, max_size=suf_len))
    s = pre + "KIH" + suf
    return s[:50] + "\n" if "KIH" in s[:50] else "KIH\n"


def inputs():
    return _gen()
