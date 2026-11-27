# MASK_UNREACHABLE
# The region (lines 29-38) is the body of fact2(), which is never called,
# so no input can reach it.
#
# Every valid input makes the reference program raise TypeError, under
# Python 3, so this module cannot reach the required clean-run rate:
#   - The main loop sets waVa = maxValue(..., waVa - 1). For waVa > 0 this
#     returns a value in [0, waVa - 1], so waVa always reaches 0.
#   - In that iteration, before the break check, the program evaluates
#     min(f - 0, 0 * e / 100). This is min(f, 0.0), which returns the
#     float 0.0 because f >= 100.
#   - maxValue then calls range(0.0, -1, -1), which raises TypeError.
# This holds for every A..F inside the stated constraints, including the
# official samples. The generator below therefore only produces inputs
# that satisfy the problem constraints and the exact input format.
from hypothesis import strategies as st

EXAMPLES = [
    "1 2 10 20 15 200\n",
    "1 2 1 2 100 1000\n",
    "17 19 22 26 55 2802\n",
    "1 2 1 2 1 100\n",
    "29 30 29 30 100 3000\n",
    "1 30 1 30 50 3000\n",
    "29 30 1 2 1 2900\n",
    "5 7 3 4 100 500\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(min_value=1, max_value=29))
    b = draw(st.integers(min_value=a + 1, max_value=30))
    c = draw(st.integers(min_value=1, max_value=29))
    d = draw(st.integers(min_value=c + 1, max_value=30))
    e = draw(st.one_of(st.integers(min_value=1, max_value=100), st.sampled_from([1, 100])))
    lo = 100 * a
    f = draw(st.one_of(st.integers(min_value=lo, max_value=3000), st.sampled_from([lo, 3000])))
    return f"{a} {b} {c} {d} {e} {f}\n"


def inputs():
    return _gen()
