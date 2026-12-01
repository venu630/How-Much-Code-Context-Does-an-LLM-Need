import math
import string
import itertools
from hypothesis import strategies as st

NANO = 10**9
MAXV = 10**13 - 1


def fmt(v, strip):
    ip = v // NANO
    fr = v % NANO
    fs = "%09d" % fr
    tz = len(fs) - len(fs.rstrip("0"))
    k = min(strip, tz)
    fs = fs[:len(fs) - k]
    if fs == "":
        return str(ip)
    return str(ip) + "." + fs


def build(vals_strips):
    lines = [str(len(vals_strips))]
    for v, s in vals_strips:
        lines.append(fmt(v, s))
    return "\n".join(lines) + "\n"


@st.composite
def value(draw):
    kind = draw(st.integers(0, 5))
    if kind <= 1:
        v = draw(st.integers(1, MAXV))
    elif kind == 2:
        # integer-ish values / multiples of powers of 2 and 5
        a = draw(st.integers(0, 20))
        b = draw(st.integers(0, 18))
        base = (2 ** a) * (5 ** b)
        if base > MAXV:
            base = 10**9
        m = draw(st.integers(1, max(1, MAXV // base)))
        v = base * m
    elif kind == 3:
        # large prime-ish cofactor values
        big = draw(st.sampled_from([1000003, 999983, 10000019, 100000007, 999999937, 1000000007, 9999999967]))
        m = draw(st.integers(1, max(1, MAXV // big)))
        v = big * m
    elif kind == 4:
        v = draw(st.integers(2, 10**6))
    else:
        v = draw(st.integers(1, 10000 - 1)) * NANO
    v = max(1, min(MAXV, v))
    strip = draw(st.integers(0, 9))
    return (v, strip)


@st.composite
def gen(draw):
    n = draw(st.integers(2, 200))
    pool = draw(st.lists(value(), min_size=1, max_size=n))
    items = []
    for _ in range(n):
        if draw(st.booleans()) and pool:
            items.append(pool[draw(st.integers(0, len(pool) - 1))])
        else:
            items.append(draw(value()))
    return build(items)


def inputs():
    return gen()


EXAMPLES = [
    "5\n7.5\n2.4\n17.000000001\n17\n16.000000000\n",
    "11\n0.9\n1\n1\n1.25\n2.30000\n5\n70\n0.000000001\n9999.999999999\n0.999999999\n1.000000001\n",
    "2\n1\n1\n",
    "2\n9999.999999999\n9999.999999999\n",
    "3\n1000.000007\n0.999999937\n9.999999967\n",
    "4\n1234.567891\n8765.432109\n0.5\n2\n",
    "6\n0.000000002\n500000000\n9999\n0.000001\n1000000\n3.141592653\n".replace("500000000", "5000"),
    "5\n1.000000007\n2.000000014\n7777.777777777\n0.001\n1000\n",
]
