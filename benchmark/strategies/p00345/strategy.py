# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0.(3)\n",
    "1.0\n",
    "5.2(143)\n",
    "0.0739\n",
    "0.(9)\n",
    "0.000001\n",
    "999999.9\n",
    "0.(00001)\n",
    "12.34(56)\n",
    "0.1\n",
]

DIG = "0123456789"


@st.composite
def _real(draw):
    rec = draw(st.booleans())
    while True:
        if rec:
            # i + 1 + p + 2 + r <= 8, r >= 1, i >= 1
            i = draw(st.integers(1, 4))
            r = draw(st.integers(1, 8 - 3 - i))
            p = draw(st.integers(0, 8 - 3 - i - r))
        else:
            i = draw(st.integers(1, 6))
            f = draw(st.integers(1, 8 - 1 - i))
        if i == 1:
            ip = draw(st.sampled_from(DIG))
        else:
            ip = draw(st.sampled_from("123456789")) + "".join(
                draw(st.lists(st.sampled_from(DIG), min_size=i - 1, max_size=i - 1)))
        if rec:
            pre = "".join(draw(st.lists(st.sampled_from(DIG), min_size=p, max_size=p)))
            rp = "".join(draw(st.lists(st.sampled_from(DIG), min_size=r, max_size=r)))
            s = ip + "." + pre + "(" + rp + ")"
            digits = ip + pre + rp
        else:
            fp = "".join(draw(st.lists(st.sampled_from(DIG), min_size=f, max_size=f)))
            s = ip + "." + fp
            digits = ip + fp
        if any(c != "0" for c in digits) and 3 <= len(s) <= 8:
            return s + "\n"
        # fallback: fix to a guaranteed positive value
        if rec:
            return "0.(1)\n"
        return "0.1\n"


def inputs():
    return _real()
