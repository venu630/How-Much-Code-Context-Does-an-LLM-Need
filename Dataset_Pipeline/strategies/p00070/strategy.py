# MASK_UNREACHABLE
from hypothesis import strategies as st


def _maxsum(n):
    nums = list(range(10))[-n:]
    return sum(x * (i + 1) for i, x in enumerate(nums))


def _minsum(n):
    nums = list(range(n))[::-1]
    return sum(x * (i + 1) for i, x in enumerate(nums))


EXAMPLES = [
    "3 10\n3 1\n",
    "1 0\n",
    "1 9\n1 10\n",
    "10 330\n10 0\n10 10000\n",
    "10 120\n10 331\n",
    "2 5\n4 30\n5 40\n6 80\n",
    "9 285\n8 10000\n7 0\n",
    "6 100\n6 0\n5 0\n1 5\n",
]


@st.composite
def _line(draw):
    n = draw(st.integers(1, 10))
    lo, hi = _minsum(n), _maxsum(n)
    if n >= 8:
        s = draw(st.one_of(
            st.integers(0, lo + 15),
            st.integers(max(0, hi - 15), hi + 5),
            st.integers(hi + 1, 10000),
        ))
    elif n == 7:
        s = draw(st.one_of(
            st.integers(0, lo + 30),
            st.integers(max(0, hi - 30), hi + 5),
            st.integers(0, 10000),
        ))
    else:
        s = draw(st.one_of(
            st.integers(0, hi + 5),
            st.integers(0, 10000),
            st.sampled_from([0, lo, hi, hi + 1, 10000]),
        ))
    s = max(0, min(10000, s))
    return "%d %d" % (n, s)


@st.composite
def _input(draw):
    lines = draw(st.lists(_line(), min_size=1, max_size=12))
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
