#!/usr/bin/env python3
import math
import operator as op
import os
import sys
from functools import reduce
from io import BytesIO, IOBase

sys.stdout, stream = IOBase(), BytesIO()
sys.stdout.flush = lambda: os.write(1, stream.getvalue()) and not stream.truncate(0) and stream.seek(0)
sys.stdout.write = lambda s: stream.write(s.encode())

input = BytesIO(os.read(0, os.fstat(0).st_size)).readline

MOD = 10**9 + 7
MODF = float(MOD)

MAGIC = 6755399441055744.0
SHRT = 65536.0

MODF_INV = 1.0 / MODF
SHRT_INV = 1.0 / SHRT

fround = lambda x: (x + MAGIC) - MAGIC
fmod = lambda a: a - MODF * fround(MODF_INV * a)
fmul = lambda a, b, c=0.0: fmod(fmod(a * SHRT) * fround(SHRT_INV * b) + a * (b - SHRT * fround(b * SHRT_INV)) + c)


def memoize(f):
    """ Memoization decorator for a function taking one or more arguments. """

    class memodict(dict):
        def __getitem__(self, *key):
            return dict.__getitem__(self, key)

        def __missing__(self, key):
            ret = self[key] = f(*key)
            return ret

    return memodict().__getitem__


@memoize
def fpow(x, y):
    if y == 0:
        return 1.0

    res = 1.0
    while y > 1:
        if y & 1 == 1:
            res = fmul(res, x)
        x = fmul(x, x)
        y >>= 1

    return fmul(res, x)


@memoize
def factorial_p(n):
    ans = 1
    if n <= MOD // 2:
        for i in range(1, n + 1):
            ans = fmul(ans, i)
    else:
        for i in range(1, MOD - n):
            ans = fmul(ans, i)
        ans = fpow(ans, MOD - 2)

        if n % 2 == 0:
            ans = MOD - ans

    return ans


@memoize
def nCr_p(n, r):
    ans = 1.0
    while (n != 0) or (r != 0):
        ans = fmul(fmul(fmul(ans, factorial_p(n)), fpow(factorial_p(r), MOD - 2)), fpow(factorial_p(n - r), MOD - 2))
        n //= MOD
        r //= MOD

    return ans


def main():
    b, w = map(int, input().split())

    inv_2 = [1.0] * (b + w)
    for i in range(b + w - 1):
        inv_2[i + 1] = fmul(inv_2[i], 500000004.0)

    for i in range(1, b + w + 1):
        res = 0.0

        for j in range(max(i - b, 0), min(w, i)):
            res += fmul(nCr_p(i - 1, j), inv_2[i])
        for j in range(w, i):
            res += fmul(nCr_p(i - 1, j), inv_2[i - 1])

        print(int(res) % MOD)


if __name__ == '__main__':
    main()
