import math
import string
import itertools
from hypothesis import strategies as st


def _is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    k = 3
    while k <= r:
        if n % k == 0:
            return False
        k += 2
    return True


def _gen(v, money, lvl):
    uc = v[lvl]
    if lvl == len(v) - 1:
        yield uc * math.floor(money / uc)
    else:
        for i in range(int(money / uc), -1, -1):
            tot = uc * i
            rem = money - tot
            if rem < v[lvl + 1]:
                yield tot
            else:
                for j in _gen(v, rem, lvl + 1):
                    yield j + tot


def _ok(vals, x, max_yields=5000, max_checks=150):
    v = sorted(vals, reverse=True)
    if min(v) > 3000:
        return False
    g = 0
    for a in v:
        g = math.gcd(g, a)
    if g > 1:
        return True  # prints NA safely
    p = []
    pmax = -1
    ys = 0
    checks = 0
    for i in _gen(v, x, 0):
        ys += 1
        if ys > max_yields:
            return False
        if i > pmax:
            checks += 1
            if checks > max_checks:
                return False
            if _is_prime(i):
                p.append(i)
                pmax = max(p)
                if pmax == x:
                    break
    return len(p) > 0


def _fmt(ds):
    out = []
    for x, vals in ds:
        out.append("%d %d" % (len(vals), x))
        for a in vals:
            out.append(str(a))
    out.append("0 0")
    return "\n".join(out) + "\n"


EXAMPLES = [
    "4 15000\n305\n260\n129\n500\n3 400\n10\n20\n30\n3 200909\n5\n9\n12\n0 0\n",
    "1 3\n1\n0 0\n",
    "2 10\n4\n6\n0 0\n",
    "1 999983\n1\n0 0\n",
    "2 7\n3\n2\n0 0\n",
    "1 5\n7\n0 0\n",
    "30 97\n1\n" + "".join("%d\n" % (1000000 - i) for i in range(29)) + "0 0\n",
    "2 2\n1\n2\n1 3\n1\n2 7\n3\n2\n0 0\n",
]


@st.composite
def _dataset(draw):
    for _ in range(8):
        kind = draw(st.integers(0, 9))
        if kind == 0:
            # gcd > 1 -> NA
            g = draw(st.integers(2, 50))
            n = draw(st.integers(1, 5))
            vals = [g * draw(st.integers(1, 40)) for _ in range(n)]
            x = draw(st.integers(1, 2000))
        elif kind == 1:
            # many types, mostly large prices
            n = draw(st.integers(5, 30))
            small = draw(st.lists(st.integers(1, 60), min_size=1, max_size=3))
            big = [draw(st.integers(1000, 1000000)) for _ in range(n - len(small))]
            vals = small + big
            x = draw(st.integers(1, 900))
        elif kind == 2:
            n = draw(st.integers(1, 3))
            vals = [draw(st.integers(1, 30)) for _ in range(n)]
            x = draw(st.integers(1, 60))
        else:
            n = draw(st.integers(1, 4))
            x = draw(st.integers(1, 1500))
            vals = [draw(st.integers(max(1, x // 40), max(2, x + 50))) for _ in range(n)]
        if _ok(vals, x):
            perm = draw(st.permutations(vals))
            return (x, list(perm))
    return (3, [1])


@st.composite
def _all(draw):
    k = draw(st.integers(1, 4))
    ds = [draw(_dataset()) for _ in range(k)]
    return _fmt(ds)


def inputs():
    return _all()
