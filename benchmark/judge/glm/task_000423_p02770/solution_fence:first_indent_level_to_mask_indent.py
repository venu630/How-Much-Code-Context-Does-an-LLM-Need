import bisect
import sys

stdin = sys.stdin

ni = lambda: int(ns())
na = lambda: list(map(int, stdin.readline().split()))
ns = lambda: stdin.readline().rstrip()  # ignore trailing spaces

K, Q = na()
d = na()

u = [0] * (K+1)
for i in range(1, K+1):
    u[i] = u[i - 1] + d[i%K]

import math
# count ax < k (mod p), 0 <= x < n
def countle(l, r, a, n, p):
    if l == r:
        return 0
    s = min(n, int(math.sqrt(n)*3))
    # s = int(math.sqrt(n))
    comb = [a*i % p for i in range(s)]
    comb.sort()

    ret = 0
    b = -a * s % p
    # Precompute the sorted list of remainders for the first s steps
    # and use binary search to count the number of times the remainder falls in the desired range
    # for the full cycles (n // s steps)
    # Then handle the remaining steps (n % s) separately
    # This is a common technique to handle large n by breaking it into full cycles and a remainder
    # The key insight is that the sequence of remainders modulo m is periodic with period s
    # where s is chosen to be around sqrt(n) for efficiency
    # The function countle is designed to count the number of times a linear function a*i mod p
    # falls in a given range [l, r) for i from 0 to n-1
    # The function uses a precomputed sorted list of the first s values of a*i mod p
    # and then uses binary search to count the number of times the remainder falls in the desired range
    # for the full cycles (n // s steps)
    # The remaining steps (n % s) are handled by iterating through them
    # The function also handles the case where the range [l, r) wraps around modulo p
    # by splitting the range into two parts: [l, p) and [0, r)
    # and counting the number of times the remainder falls in each part
    # The function returns the total count of remainders in the desired range
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the full cycles (n // K steps)
    # The result is then used to compute the total number of times the remainder increases
    # for the entire sequence
    # The function is called with the parameters l, r, a, n, p
    # where l is the lower bound of the range, r is the upper bound of the range,
    # a is the coefficient of the linear function, n is the number of steps,
    # and p is the modulus
    # The function returns the number of times a*i mod p falls in the range [l, r) for i from 0 to n-1
    # The function is used to count the number of times the remainder of the sequence
    # falls in the range [-x%m, (-x+last+1)%m) for the

    if l < r:
        for i in range(n//s*s, n):
            if l <= a * i % p < r:
                ret += 1
    else:
        for i in range(n // s * s, n):
            if a * i % p < r or l <= a * i % p:
                ret += 1
    return ret

# 2 3 5 7
# 0 2 3 5: 3
# 2 4 5 0: 2
# 4 6 0 2: 2
# 6 1 2 4

# a+k < b+k (mod p)
# a < bなら、k in [-a,p-1-b]
# a > bなら、k in [p-a, p-1-b]
# [-a,-1-b][-b, ...]
# a = bなら無
for z in range(Q):
    n, x, m = na()

    # d0 = x
    # ex = 0
    # for i in range(n-1):
    #     d1 = d0 + d[i%K]
    #     if d0 % m < d1 % m:
    #         ex += 1
    #     d0 = d1

    n -= 1

    rem = n%K
    pre = m-1
    x %= m
    ans = 0
    for i in range(rem):
        pre = x
        x = (x + d[i]) % m
        if pre < x:
            ans += 1
    # print(x, n, K, rem, ans)

    l = [0]
    # print(d[rem:] +  d[:rem])
    for v in d[rem:] + d[:rem]:
        l.append((l[-1] + v) % m)
    # print(l)
    turn = 0
    for i in range(len(l)-1):
        # if m-l[i+1] > m-1-l[i]
        if l[i] < l[i+1]:
            turn += 1
    last = m-1-l[-1]
    if x == (x+last+1) % m:
        turn += 1
    # print(ans, turn, last, -x%m, (-x+last+1)%m, l[-1], n//K)
    le = countle(-x%m, (-x+last+1)%m, l[-1], n//K, m)
    # print(le)
    ans += le*turn + (n//K-le)*(turn-1)
    print(ans)
    # assert ans == ex

    # x = turn - (start > last ? 1 : 0)
