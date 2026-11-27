def examA():
    N = LI()
    N.sort()
    if N[0]==N[1] and N[0]!=N[2]:
        print("Yes")
    elif N[1]==N[2] and N[0]!=N[2]:
        print("Yes")
    else:
        print("No")
    return

def examB():
    N = I()
    A = LI()
    for a in A:
        if a%2==0:
            if a%3!=0 and a%5!=0:
                print("DENIED")
                return
    print("APPROVED")
    return

def examC():
    N = I()
    S = [SI()for _ in range(N)]
    d = defaultdict(int)
    for s in S:
        d[s] += 1
    t = max(d.values())
    ans = []
    for s in S:
        if d[s]==t:
            ans.append(s)
            d[s] = 0
    ans.sort()
    for v in ans:
        print(v)
    return

def examD():
    N, K = LI()
    A = LI()


    ans = 0
    print(ans)
    return

def examE():
    S = SI()
    N = len(S)
    flag = False
    ans = 0
    index4 = [0]*N
    for i,s in enumerate(S):
        if int(s)>4:
            continue
        elif int(s)==4:
            index4[i] = 1
        else:
            index4[i] = 2
    f = False
    for i in range(N-1,-1,-1):
        if f:
            if index4[i]>=1:
                index4[i] = 2
            else:
                index4[i] = 0
        else:
            if index4[i] == 1:
                index4[i] = index4[(i + 1)-N]
        if index4[i] == 0:
            f = False
        if index4[i] == 2:
            f = True
    #print(index4)
    index5 = [0]*N
    for i,s in enumerate(S):
        if int(s)<5:
            continue
        elif int(s)==5:
            index5[i] = 1
        else:
            index5[i] = 2
    f = False
    for i in range(N-1,-1,-1):
        if f:
            if index5[i]>=1:
                index5[i] = 2
            else:
                index5[i] = 0
        else:
            if index5[i] == 1:
                index5[i] = index5[(i + 1)-N]
        if index5[i] == 0:
            f = False
        if index5[i] == 2:
            f = True
    for i in range(N):
        #print(ans)
        s = input()
        n = len(s)
        dp0 = 0  # no carry
        dp1 = 1  # carry (we've overpaid by 1 at current position)

        for i in range(n):
            d = int(s[i])
            # no carry to this position
            ndp0 = min(dp0 + d, dp1 + d + 1)
            # carry to this position (we have extra 1 from previous overpayment)
            ndp1 = min(dp0 + (10 - d), dp1 + (10 - (d + 1)))
            dp0, dp1 = ndp0, ndp1

        print(min(dp0, dp1 + 1))

        if index5[i]==2:
            flag = True
            ans += 11-int(S[i])
        else:
            ans += int(S[i])
    print(ans)
    return

def examF():
    ans = 0
    print(ans)
    return

import sys,copy,bisect,itertools,heapq,math,random
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
_ep = 10**(-12)
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examE()

"""
4396817
"""
