import math
import fractions
import sys
import bisect
import heapq  
import collections
from collections import Counter
from collections import deque
import pprint
import itertools

   input()

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


    arr = []
    temp = n
        return arr

            cnt = 0
                cnt += 1
                temp //= i
            arr.append([i, cnt])

        arr.append([temp, 1])

        arr.append([n, 1])

    return arr


    x = 1
            x *= a % mod
        n >>= 1
        a *= a % mod
    return x % mod


        return 1
    a = n
    tmp = n - 1
        a = a * tmp % mod
        tmp -= 1
    return a

        self.n = n
        self.parents = [-1] * n

            return x
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

        x = self.find(x)
        y = self.find(y)

            return

            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

        return -self.parents[self.find(x)]

        return self.find(x) == self.find(y)

        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

        return [i for i, x in enumerate(self.parents) if x < 0]

        return len(self.roots())

        return {r: self.members(r) for r in self.roots()}

        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

    divisors = []
            divisors.append(i)
                divisors.append(n//i)

    divisors.sort()
    return divisors


a.sort()
    a1.append(a1[-1]+num)
    return a1[r]-a1[l]
    inv_t += [inv_t[mod % i] * (mod - int(mod / i)) % mod]
    return a*inv_t[b]%mod
[MASK]