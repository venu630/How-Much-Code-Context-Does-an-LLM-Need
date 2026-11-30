mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left

# ... 



 

def main():

    # ... 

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

    # ... 

    kh = []
    for i in c:
        for j in range(N):
            if j not in i:
                break
        else:
            kh.append(i)
 

    # ... 

    print(ans)
 
#####################################################ライブラリ集ここから

# ... 








def conbination(n, r, mod, test=False):
    if n <= 0:
        return 0
    if r == 0:
        return 1
    if r < 0:
        return 0
    if r == 1:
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
    if test:
        # print(f"{n}C{r} = {ret}")
        pass
    return ret

# ... 
