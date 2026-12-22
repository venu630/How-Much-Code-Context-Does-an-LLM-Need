# MASK_UNREACHABLE
import hypothesis.strategies as st

# The reference program's take2 generator raises StopIteration inside a
# generator for every data line, which becomes RuntimeError (PEP 479).
# The only inputs that run cleanly contain just the N line; then xyuv is
# empty and solve() returns early, so the region of interest is never run.


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    return "%d\n" % n


def inputs():
    return _gen()


EXAMPLES = [
    "1\n",
    "2\n",
    "3\n",
    "5\n",
    "15\n",
    "100\n",
    "200\n",
]
