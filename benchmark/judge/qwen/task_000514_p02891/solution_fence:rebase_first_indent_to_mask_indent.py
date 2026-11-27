from collections import defaultdict, deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys
import random
import itertools
import math
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt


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


def gcd(x, y):
    if y == 0:
        return x
    return gcd(y, x % y)


def my_index_multi(l, x):
    return [i for i, _x in enumerate(l) if _x == x]


mod = 1000000007
inf = float('INF')


def A():
    S = input()
    S.rstrip('\n')
    K = II()

    i = 0
    ans = 0
    A = 1
    def A():
        S = input()
        S = S.rstrip('\n')
        K = II()

        n = len(S)
        # Count consecutive same characters in one copy of S
        # Also handle the case where the string is all same characters
        if len(set(S)) == 1:
            # If all characters are same, in one copy we need (n-1)//2 operations
            # For K copies, we need to consider the connection between copies too
            # But if all same, then in T we have n*K same chars in a row
            # Minimum operations to make adjacent different: ceil((n*K - 1)/2) = (n*K - 1 + 1)//2 = (n*K)//2
            # Actually for a run of L same characters, need (L-1)//2 operations
            # For L = n*K, operations = (n*K - 1) // 2
            # But sample: "qq", K=81 -> n=2, total length=162, (162-1)//2 = 80.5 -> 80, but expected 81
            # Let's reconsider: for "qq", T="qqqq...qq" (162 q's). To make adjacent different:
            # q q q q ... -> change every second q: q x q x ... so need 81 changes for 162 chars
            # Formula: for a run of L identical chars, need (L) // 2 operations
            # Because positions 1,3,5,... need to change (0-indexed: 1,3,5,...)
            # For L=2: 1 operation; L=4: 2 operations; L=162: 81 operations
            print((n * K) // 2)
            return

        # Count operations needed for one copy
        ops_one = 0
        i = 0
        while i < n:
            j = i
            while j < n and S[j] == S[i]:
                j += 1
            length = j - i
            ops_one += length // 2
            i = j

        # Check if first and last characters are same (for circular connection between copies)
        if S[0] == S[-1]:
            # Count leading and trailing same characters
            left_count = 0
            for i in range(n):
                if S[i] == S[0]:
                    left_count += 1
                else:
                    break

            right_count = 0
            for i in range(n-1, -1, -1):
                if S[i] == S[-1]:
                    right_count += 1
                else:
                    break

            # In one copy, the leading and trailing are counted separately in ops_one
            # But when concatenating, the boundary between copies might create longer runs
            # For K copies, the boundary between copy i and i+1 will connect right_count of copy i with left_count of copy i+1
            # So total operations = ops_one * K - adjustments for boundaries

            # In the first copy, the trailing part is counted as right_count // 2
            # In the second copy, the leading part is counted as left_count // 2
            # But when connected, the combined run is right_count + left_count, which needs (right_count + left_count) // 2 operations
            # So we overcounted by: (right_count // 2 + left_count // 2) - ((right_count + left_count) // 2)

            # For K copies, there are (K-1) boundaries
            # So total = ops_one * K - (K-1) * ((right_count // 2 + left_count // 2) - ((right_count + left_count) // 2))

            # Simplify: the saving per boundary is (right_count // 2 + left_count // 2) - ((right_count + left_count) // 2)
            # This saving is 0 or 1. It's 1 when both right_count and left_count are odd.
            saving_per_boundary = (right_count // 2 + left_count // 2) - ((right_count + left_count) // 2)

            ans = ops_one * K - saving_per_boundary * (K - 1)
        else:
            ans = ops_one * K

        print(ans)
        return

    print(ans*K)

    return

# B


def B():
    N, K = map(int, input().split())
    h = LI()
    count = 0

    for i in h:
        if i >= K:
            count += 1
        else:
            continue
    print(count)
    return

# C


def C():
    N = II()
    A = LI()
    J = [0] * N
    for i, n in enumerate(A):
        J[n-1] = i+1
    for s in J:
        print(s, end=" ")

    return

# D


def D():
    A, B = map(int, input().split())
    g = gcd(A, B)
    # go = g
    # myset = set([1])
    sq = int(sqrt(g)) + 2
    ans = 1

    for i in range(2, sq):
        if g % i == 0:
            ans += 1
        while g % i == 0:
            g /= i

            # myset.add(i)
        if g == 1:
            break
        if i == sq - 1:
            # myset.add(go)
            ans += 1

    print(ans)

    return

# E


def E():
    N, M = LI()
    bit_max = 1 << N
    dp = [[inf for i in range(bit_max)] for j in range(M+1)]
    dp[0][0] = 0

    for i in range(M):
        a, b = LI()

        c = LI()
        bit = 0

        for d in c:
            bit |= 1 << (d-1)

        for w in range(bit_max):

            t = w | bit
            cost = dp[i][w] + a

            dp[i+1][t] = min(dp[i+1][t], cost)

            dp[i+1][w] = min(dp[i][w], dp[i+1][w])

    print(-1) if dp[-1][-1] == inf else print(dp[-1][-1])

    return

# F


def F():
    N, M = LI()

    value = [0] * M
    power = [0] * M
    for i in range(M):
        a, b = LI()
        value[i] = a
        c = LI()
        L = ['0'] * N
        for k in c:
            L[k - 1] = '1'
        bint = ''.join(L)
        power[i] = int(bint, 2)
    bint = ''.join(list(['1'] * N))
    dp = [inf] * (int(bint, 2)+1)
    t = 0
    cost = 0

    dp[0] = 0
    for s in range(int(bint, 2) + 1):
        for i in range(M):
            t = s | power[i]
            cost = dp[s] + value[i]
            dp[t] = min(dp[t], cost)
    print(-1) if(dp[-1] == inf) else print(dp[-1])

    return

    # you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")


def solution(S):
    # write your code in Python 3.6
    import math

    vowels = "AIUEO"
    count = 0
    consonants = 0
    newC = []
    newV = []

    for i in S[:-1]:
        if i in vowels:
            count += 1
            newV.append(i)
        else:
            consonants += 1
            newC.append(i)

    if consonants < count or consonants - 2 > count:
        return 0

    a = math.factorial(len(set(newC))) * math.factorial(len(set(newV)))
    return a

    pass


# Solve
if __name__ == '__main__':
    A()
