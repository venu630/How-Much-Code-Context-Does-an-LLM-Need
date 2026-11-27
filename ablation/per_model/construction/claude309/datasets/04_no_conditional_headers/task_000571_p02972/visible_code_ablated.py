mod = 10**9 + 7
from collections import deque

def main():
    N = iip(False)
    A = iip(True)

    result = [0] * (N+2)
    ans = []

    [MASK]


    print(sum(result))

    #print(result)
    for i, res in enumerate(result):
            ans.append(i)
    split_print_space(ans)


#####################################################ライブラリ集ここから

def split_print_space(s):
    print(" ".join([str(i) for i in s]))

def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def searchsorted(sorted_list, n, side):
        raise Exception("sideはrightかleftで指定してください")

    l = 0
    r = len(sorted_list)

        #print(sorted_list)
        return len(sorted_list)
        return 0

    while r-l > 1:
        x = (l+r)//2
            r = x
            l = x
                r = x
                l = x

            return r - 1
            return r

            return l + 1
            return l


def iip(listed):
    ret = [int(i) for i in input().split()]
        return ret[0]
    return ret

def soinsuu_bunkai(n):
    ret = []
    for i in range(2, int(n**0.5)+1):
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
    for i in range(n-r+1, n+1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r+1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
        #print(f"{n}C{r} = {ret}")
        pass
    return ret


def inv(n, mod):
    return power(n, mod-2)

def power(n, p):
        return 1
        return (power(n, p//2) ** 2) % mod
        return (n * power(n, p-1)) % mod


    main()