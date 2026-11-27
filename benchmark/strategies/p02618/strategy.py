# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(c, rows):
    lines = [str(len(rows)), " ".join(map(str, c))]
    for r in rows:
        lines.append(" ".join(map(str, r)))
    return "\n".join(lines) + "\n"


def _pseudo(n, mod, seed):
    out = []
    x = seed
    for _ in range(n):
        x = (x * 1103515245 + 12345) % (2 ** 31)
        out.append(x % mod)
    return out


def _pseudo_case(D, seed, cmax=101, smax=20001):
    c = _pseudo(26, cmax, seed)
    flat = _pseudo(26 * D, smax, seed + 7)
    rows = [flat[i * 26:(i + 1) * 26] for i in range(D)]
    return _fmt(c, rows)


SAMPLE = """5
86 90 69 51 2 96 71 47 88 34 45 46 89 34 31 38 97 84 41 80 14 4 50 83 7 82
19771 12979 18912 10432 10544 12928 13403 3047 10527 9740 8100 92 2856 14730 1396 15905 6534 4650 11469 3628 8433 2994 10899 16396 18355 11424
6674 17707 13855 16407 12232 2886 11908 1705 5000 1537 10440 10711 4917 10770 17272 15364 19277 18094 3929 3705 7169 6159 18683 15410 9092 4570
6878 4239 19925 1799 375 9563 3445 5658 19857 11401 6997 6498 19933 3848 2426 2146 19745 16880 17773 18359 3921 14172 16730 11157 5439 256
8633 15862 15303 10749 18499 7792 10317 5901 9395 11433 3514 3959 5202 19850 19469 9790 5653 784 18500 10552 17975 16615 7852 197 8471 7452
19855 17918 7990 10572 4333 438 9140 9104 12622 4985 12319 4028 19922 12132 16259 17476 2976 547 19195 19830 16285 4806 4471 9457 2864 2192
"""

EXAMPLES = [
    SAMPLE,
    _fmt([0] * 26, [[0] * 26]),
    _fmt([100] * 26, [[20000] * 26]),
    _fmt([100] * 26, [[0] * 26 for _ in range(10)]),
    _fmt([0] * 26, [[20000] * 26 for _ in range(7)]),
    _pseudo_case(30, 12345),
    _pseudo_case(40, 4242, cmax=101, smax=50),
    _pseudo_case(2, 77),
]


@st.composite
def _gen(draw):
    D = draw(st.one_of(st.integers(1, 5), st.integers(1, 20), st.integers(20, 50)))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        cval = st.integers(0, 100)
        sval = st.integers(0, 20000)
    elif mode == 1:
        cval = st.sampled_from([0, 1, 50, 99, 100])
        sval = st.sampled_from([0, 1, 10000, 19999, 20000])
    elif mode == 2:
        cval = st.integers(90, 100)
        sval = st.integers(0, 100)
    elif mode == 3:
        cval = st.integers(0, 3)
        sval = st.integers(19000, 20000)
    else:
        cval = st.integers(0, 100)
        sval = st.integers(0, 3)
    c = draw(st.lists(cval, min_size=26, max_size=26))
    rows = [draw(st.lists(sval, min_size=26, max_size=26)) for _ in range(D)]
    return _fmt(c, rows)


def inputs():
    return _gen()
