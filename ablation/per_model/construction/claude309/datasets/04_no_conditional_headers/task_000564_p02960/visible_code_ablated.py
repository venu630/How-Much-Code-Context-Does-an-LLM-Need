mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left

def iip(listed):
    ret = [int(i) for i in input().split()]
        return ret[0]
    return ret

def iip_ord():
    return [ord(i) - ord("a") for i in input()]


def main():
    S = input()
    S = [int(i) if not i == "?" else False for i in S]
    #print(S)

    S.reverse()


    dp = [[0 for _ in range(13)] for _ in range(len(S)+1)]
    dp[0][0] = 1

    kake = 4
    for keta, s in enumerate(S, 1):
        kake *= 10
        kake %= 13
        #print(kake)

        [MASK]

    #for s, i in zip(dp, S):
    #    print(sum(s) % mod)
    #    print(i)

    print(dp[len(S)][5])
    #print()
    #print(next)
    #print(next[5])


def solve():
    N, M = iip(True)
    lines = {}
    for i in range(N):
        lines[i] = []

    for i in range(M):
        a, b = iip(True)
        lines[a-1].append(b-1)
        lines[b-1].append(a-1)

    c = [[0]]
    for a in range(1, N):
        n = []
        for i in c:
            for j in range(N):
                    continue
                ct = [k for k in i]
                ct.append(j)
                n.append(ct)
        c = n

    kh = []
    for i in c:
        for j in range(N):
                break
        else:
            kh.append(i)

    ans = 0
    for root in kh:
        for i in range(N):
                ans += 1
                break
                    break

    print(ans)

#####################################################ライブラリ集ここから

def split_print_space(s):
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def koenai_saidai_x_index(sorted_list, n):
    l = 0
    r = len(sorted_list)
        return False
        return False

    while r - l > 1:
        x = (l + r) // 2
            return x
            r = x
            l = x
    return l


def searchsorted(sorted_list, n, side):
        raise Exception("sideはrightかleftで指定してください")

    l = 0
    r = len(sorted_list)

        # print(sorted_list)
        return len(sorted_list)
        return 0

    while r - l > 1:
        x = (l + r) // 2
            r = x
            l = x
                r = x
                l = x

            return r - 1
            return r

            return l + 1
            return l


def soinsuu_bunkai(n):
    ret = []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n //= i
            ret.append(i)
            break
        ret.append(n)
    return ret


def conbination(n, r, mod, test=False):
        return 0
        return 1
        return 0
        return n
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
        # print(f"{n}C{r} = {ret}")
        pass
    return ret


def inv(n, mod):
    return power(n, mod - 2)


def power(n, p, mod_= mod):
        return 1
        return (power(n, p // 2, mod_) ** 2) % mod_
        return (n * power(n, p - 1, mod_)) % mod_


    main()