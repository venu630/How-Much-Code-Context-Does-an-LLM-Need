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


def LI():   input()


def LF():   input()


def LI_():     input()


def II():  input()


def IF():  input()


def LS():   input()


def S():  input()


def IR(n):      


def LIR(n):      


def FR(n):      


def LFR(n):      


def LIR_(n):      


def SR(n):      


def LSR(n):      


def gcd(x, y):
         
        


def my_index_multi(l, x):
              


def sosu(x):
    for i in range(2, int(sqrt(x)+1)):
             
     


mod = 1000000007
inf = float('INF')


def A():
    K, X= LI()

        print('Yes')
        print('No')


    



def B():
    N=II()
    S=input().rstrip()
    ans=0
    [MASK]
    print(ans)



    



def true():
    S = input()
    S = S[:-1]

    tmp = 0
    for x in range(1 << (len(S)-1)):
        func = S[-1]
        for i in range(len(S)-1):
                tmp += int(func)
                func = S[-2-i]
                func = S[-2-i]+func
        tmp += int(func)
    print(tmp)

    


def flagcounter(x):
         
         


def C():
    X = II()
        print(2)
        
    while(1):
            print(X)
            
        X += 1

    


def D():
    N, K = LI()
    R, S, P = LI()
    T=list(input().rstrip())
    ans = 0
    for j in range(K):
            ans += P
            ans += S
            ans += R
    j = 0
    rps=['r','p','s']

    for i in range(K, N):
                j += 1
                
            T[i]=rps[rps.index(T[i+K])-1]
            j += 1
            
            ans += P
            ans += S
            ans += R
        j += 1
    print(ans)
    


def Dsyakutori():

    N, K = LI()
    A = LI()
    MAX = sum(A)
        print(0)
        
    Temp = MAX
    ans = 1
    for i in range(N):
        Temp = Temp-A[i]
            ans += 1
            T = Temp+A[i]
            
    Temp = T
    ckeep = N
    for k in range(N):
        c = N-1
        i -= 1
        Temp = T

        for j in range(N):
            Temp = Temp-A[c]
                ans += 1

                ans += i
                ckeep = c
                
                ckeep = c
                
            c -= 1
            
        T = T+A[i]
    print(ans)

    



def E():
    N, M= LI()
    A = LI()
    A.sort(reverse=True)
    B=[0]*(N+1)
    for i in range(1,N+1):
        B[i]=B[i-1]+A[i-1]
    D=[0]*(2*10**5+1)
    for i in range(N):
        D[A[i]]+=1
    for i in range(len(D)-1,0,-1):
        D[i-1]+=D[i]
    l=-1
    r=2*10**5+1
    while r-l>1:
        m=(l+r)//2
        s=0
        for i in range(N):
            s+=D[max(1,m-A[i])]
            l=m
            r=m
    ans=0
    s=0
    for i in range(N):
        v=max(0,r-A[i])
        t=max(0,min(D[v],M-s))
        ans+=B[t]+t*A[i]
        s+=t
    ans+=l*(M-s)
    print(ans)

    
    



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

    



def solution(S):
    N = len(S)

    pass



    B()