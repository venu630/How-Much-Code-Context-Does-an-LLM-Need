def examA():
    K, X = LI()
    if K*500>=X:
        ans = "Yes"
    else:
        ans = "No"
    print(ans)
    return

def examB():
    N = I()
    S = SI()
    ans = 0
    for i in range(N-2):
        if S[i:i+3]=="ABC":
            ans +=1
    print(ans)
    return

def examC():
    N = I()
    P = LI()
    Q = LI()
    Cp = [i for i in itertools.permutations(P,N)]; Cp.sort()
    Cq = [i for i in itertools.permutations(Q, N)]; Cq.sort()
#    print(Cp)
#    print(Cq)
    for k,i in enumerate(Cp):
        flag = True
        for j in range(N):
            if P[j]!=i[j]:
                flag = False
                break
        if flag:
            a = k
            break
    for k,i in enumerate(Cq):
        flag = True
        for j in range(N):
            if Q[j]!=i[j]:
                flag = False
                break
        if flag:
            b = k
            break
    ans = abs(a-b)
    print(ans)
    return

def gcd(x,y):
    if y==0:
        return x
    while(y!=0):
        x, y = y,x%y
    return x
def lcm(x, y):
    return x * y // gcd(x, y)
def examD():
    N, M = LI()
    A = LI()
    flag = 0
    for i in range(1,32):
        if A[0]%(2**i)==0:
            flag +=1
        else:
            break
#    print(flag)
    # Check if all a_i have the same power of 2
    def v2(x):
        cnt = 0
        while x % 2 == 0:
            cnt += 1
            x //= 2
        return cnt
    
    base_v2 = v2(A[0])
    for i in range(1, N):
        if v2(A[i]) != base_v2:
            print(0)
            return
    
    # Now compute b_i = a_i // 2
    B = [a // 2 for a in A]
    
    # Compute L = lcm(B)
    cur = B[0]
    for i in range(1, N):
        cur = lcm(cur, B[i])
        if cur > M:  # if L > M, then no multiples in range
            print(0)
            return
    
    # Count odd multiples of cur in [1, M]
    # Odd multiples are cur, 3*cur, 5*cur, ...
    # The k-th odd multiple is (2k-1)*cur
    # We need (2k-1)*cur <= M
    # So 2k-1 <= M//cur
    # k <= (M//cur + 1) // 2
    max_odd = M // cur
    ans = (max_odd + 1) // 2
    print(ans)
    cur = A[0]
    for i in range(1,N):
        cur = lcm(cur,A[i])
        if cur>2*M:
            print(0)
            return
    ans = 1 + (M-cur//2)//cur
    print(ans)
    return

def examE():
    N = I()
    C = LI()


    return

import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examD()
