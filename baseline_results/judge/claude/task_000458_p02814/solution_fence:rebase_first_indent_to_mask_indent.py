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
    Looking at the problem, I need to find semi-common multiples of array A between 1 and M.

    A semi-common multiple X satisfies: X = a_k × (p + 0.5) for some non-negative integer p, for every k.

    This means X = a_k × (2p+1) / 2, so 2X = a_k × (2p+1), meaning 2X must be an odd multiple of a_k.

    So 2X must be divisible by a_k, but X must NOT be divisible by a_k (since 2p+1 is odd).

    Let me think differently: 2X = a_k × (odd number). So if we write a_k = 2^s × m where m is odd, then 2X must have exactly the same power of 2 as a_k (since multiplying by an odd number doesn't change the power of 2).

    So the power of 2 in 2X must equal the power of 2 in a_k for all k.

    This means all a_k must have the same power of 2 (let's call it 2^f), and 2X must have power of 2 equal to f.

    Since 2X has one more factor of 2 than X, X must have power of 2 equal to f-1.

    The `flag` variable counts the power of 2 in A[0]. If any a_i has a different power of 2, the answer is 0.

    Then, 2X must be a common multiple of all a_k, and specifically an odd multiple. The LCM of all a_k divides 2X, and 2X/LCM must be odd.

    So 2X = LCM × (odd), meaning X = LCM/2 × (odd). The smallest such X is LCM/2 (when odd=1), and they are spaced LCM apart.

    The mask should check that all elements have the same power of 2 as A[0], otherwise print 0 and return.

    for i in range(1,N):
        cnt = 0
        for j in range(1,32):
            if A[i]%(2**j)==0:
                cnt+=1
            else:
                break
        if cnt!=flag:
            print(0)
            return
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
