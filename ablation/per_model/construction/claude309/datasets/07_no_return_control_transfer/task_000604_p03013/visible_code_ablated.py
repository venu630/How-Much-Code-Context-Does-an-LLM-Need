mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

def iip(listed=True):
    ret = [int(i) for i in input().split()]
    if len(ret) == 1 and not listed:
         
     

def iip_ord():
           input()


def main():
    ans = solve()
    if ans is not None:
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
    if s:
        print("Yes")
    else:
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
    if len(sorted_list) == 0:
         
    if sorted_list[0] > n:
         

    while r - l > 1:
        x = (l + r) // 2
        if sorted_list[x] == n:
             
        elif sorted_list[x] > n:
            r = x
        else:
            l = x
     


def searchsorted(sorted_list, n, side):
    if side not in ["right", "left"]:
         

    l = 0
    r = len(sorted_list)

    if n > sorted_list[-1]:
        # print(sorted_list)
         
    if n < sorted_list[0]:
         

    while r - l > 1:
        x = (l + r) // 2
        if sorted_list[x] > n:
            r = x
        elif sorted_list[x] < n:
            l = x
        else:
            if side == "left":
                r = x
            elif side == "right":
                l = x

    if side == "left":
        if sorted_list[l] == n:
               
        else:
             

    if side == "right":
        if sorted_list[l] == n:
               
        else:
             


def soinsuu_bunkai(n):
    ret = []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n //= i
            ret.append(i)
        if i > n:
            
    if n != 1:
        ret.append(n)
     


def conbination(n, r, mod, test=False):
    if n <= 0:
         
    if r == 0:
         
    if r < 0:
         
    if r == 1:
         
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
    if test:
        # print(f"{n}C{r} = {ret}")
        pass
     


def inv(n, mod):
        


def power(n, p, mod_= mod):
    if p == 0:
         
    if p % 2 == 0:
                 
    if p % 2 == 1:
                 


if __name__ == "__main__":
    main()