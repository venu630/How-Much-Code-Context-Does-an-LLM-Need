mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

def iip(listed=True):
    ret = [int(i) for i in input().split()]
        return ret[0]
    return ret

def iip_ord():
    return [ord(i) - ord("a") for i in input()]


def main():
    ans = solve()
        print(ans)

def solve():
    N, M = iip(False)
    A = [iip(False) for i in range(M)]

    dp = [0 for i in range(N+1)]
    dp[0] = 1
    dp[1] = 1

    for i in A:
        dp[i] = False

    [MASK]

        #print(dp)
    print(dp[-1] % mod)


#####################################################ライブラリ集ここから

def YesNo(s):
        print("Yes")
        print("No")


def fprint(s):
    for i in s:
        print(i)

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