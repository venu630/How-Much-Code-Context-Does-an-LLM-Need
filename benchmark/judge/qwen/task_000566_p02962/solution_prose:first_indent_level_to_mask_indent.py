#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
def LI(): return list(map(int, input().split()))
def LF(): return list(map(float, input().split()))
def LI_(): return list(map(lambda x: int(x)-1, input().split()))
def II(): return int(input())
def IF(): return float(input())
def LS(): return list(map(list, input().split()))
def S(): return list(input().rstrip())
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = float('INF')

#A
def A():
    a, b = LI()
    if (a + b) % 2:
        print("IMPOSSIBLE")
        return
    print((a + b) // 2)
    return

#B
def B():
    n = II()
    p = LI()
    for j in range(n - 1):
        if p[j] > p[j + 1]:
            break
    else:
        print("YES")
        return
    for i in range(n):
        for k in range(i+1, n):
            pi = p[::1]
            pi[i], pi[k] = pi[k], pi[i]
            for j in range(n-1):
                if pi[j] > pi[j + 1]:
                    break
            else:
                print("YES")
                return
    print("NO")
    return

#C
def C():
    n = II()
    a = LI()
    b = LI()
    ans = 0
    for i in range(n):
        if a[i] >= b[i]:
            ans += b[i]
            continue
        ans += a[i]
        b[i] -= a[i]
        if a[i + 1] >= b[i]:
            ans += b[i]
            a[i + 1] -= b[i]
            continue
        ans += a[i + 1]
        a[i + 1] = 0
    print(ans)
    return

#D
def D():
    s = S()
    s = s[::-1]
    dp = [[0] * 13 for _ in range(len(s))]
    remain = 1
    if s[0] == "?":
        for i in range(10):
            dp[0][i] = 1
    else:
        dp[0][int(s[0])] = 1
    for i in range(1, len(s)):
        remain = (remain * 10) % 13
        dpi = dp[i]
        dpi1 = dp[i-1]
        if s[i] == "?":
            for k in range(10):
                for j in range(13):
                    dpi[(j + remain * k) % 13] += dpi1[j]
                    dpi[(j + remain * k) % 13] %= mod
        else:
            for j in range(13):
                dpi[(j + remain * int(s[i])) % 13] += dpi1[j]
    print(dp[-1][5])
    return

#E
def E():
    k = II()
    x, y = LI()
    return

#F
def F():
    s = S()
    t = S()
    lens = len(s)
    lent = len(t)
    ans = 0
    for i in range(lens):
        if s[i] == t[0]:
            k = 0
            check = defaultdict(list)
            check = defaultdict(list)
            for j in range(lent):
                if s[(i + j) % lens] != t[j]:
                    break
            else:
                # t is a substring of some repetition of s
                # Check if t can be repeated infinitely
                # This happens iff t is made of repetitions of a substring that matches s's period
                # Specifically, if s^∞ contains t^∞, then t must be composed of the same fundamental period as s
                # We check if t is a substring of s^∞, and then check if t^∞ is also in s^∞
                # This is equivalent to checking if t is in s^∞ and gcd(|s|, |t|) period condition
                # Actually, the condition for infinite i is that t^∞ is a substring of s^∞
                # Which happens iff t is a substring of s^∞ and s^∞ and t^∞ commute (i.e., they are powers of same string)
                # Simpler: t^∞ ⊆ s^∞ iff t is a substring of s^∞ and |s| * k = |t| * l for some k,l > 0 and s^k = t^l
                # But actually, the necessary and sufficient condition is that s and t are powers of the same string
                
                # First check if t is substring of s^∞ (we already did that above)
                # Now check if t^∞ is substring of s^∞
                # This is true iff s and t are powers of the same string
                # i.e., s = u^a, t = u^b for some string u and integers a,b ≥ 1
                
                # Check if s and t have same minimal period
                def get_min_period(str):
                    n = len(str)
                    for i in range(1, n+1):
                        if n % i == 0 and str == str[:i] * (n // i):
                            return i
                    return n
                
                period_s = get_min_period(s)
                period_t = get_min_period(t)
                
                # Check if s and t are powers of same string
                if s[:period_s] == t[:period_t] and period_s * len(t) == period_t * len(s):
                    print(-1)
                    return
                
                # Otherwise, find maximum i such that t^i is substring of s^j for some j
                # We need to find maximum i where t^i is substring of s^j for some j
                # Since s^∞ is periodic with period |s|, we can consider s repeated enough times
                # The maximum i is bounded by the number of times t can fit in s repeated enough times
                
                # We'll find the maximum i by checking how many consecutive t's we can fit
                # in s repeated enough times (say 2*|s| + |t| times to be safe)
                
                # Build s repeated enough times
                max_len = 2 * lens + lent * 5  # enough to cover possible repetitions
                s_repeated = (s * ((max_len // lens) + 2))[:max_len]
                
                # For each possible starting position in s_repeated, find how many t's we can fit
                max_i = 0
                for start in range(lens):
                    count = 0
                    pos = start
                    while pos + lent <= len(s_repeated):
                        if s_repeated[pos:pos+lent] == t:
                            count += 1
                            pos += lent
                        else:
                            break
                    max_i = max(max_i, count)
                
                print(max_i)
                return
        
    print(ans)
    return

#Solve
if __name__ == '__main__':
    F()
