import bisect
from collections import deque

"""
def pl(d,k):

    now = d
    ind = bisect.bisect_left(dlis,d)

    while ind > 0:
        dic[dlis[ind]] += 1

        if dic[dlis[ind]] % k == 0:
            dic[dlis[ind]] = 0
        else:
            break

        ind -= 1

    

def able(k):

    ndep = A[0]
    for i in range(len(dlis)):
        dic[dlis[i]] = 0

    for i in range(N-1):
        i += 1
        if ndep < A[i]:
            dic[A[i]] = 0
            ndep = A[i]
        else:
            ndep = A[i]
            pl(ndep,k)

    print (dic,k)
    if dic[dlis[0]] < k:
        return True
    else:
        return False
"""

def updiv(a,b):
    if a % b == 0:
        return a // b
    else:
        return a // b + 1
    

def able(k):

    nq = deque([1])
    num = deque([0])

    for i in range(N+1):

        if i < N:
            if A[i] > nq[0]:
                nq.append(A[i])
                num.append(1)
            else:
                while nq and nq[0] < A[i]:
                    nq.popleft()
                    num.popleft()
                if nq and nq[0] == A[i]:
                    num[0] += 1
                else:
                    nq.appendleft(A[i])
                    num.appendleft(1)
        #print (k,A[i])
        #print (nq)
        #print (num)
    
    if num[0] <= k+1:
        return True
    else:
        return False


N = int(input())

A = list(map(int,input().split()))
A.append(1)

l = 0
r = N

while r - l != 1 :

    m = (l + r) // 2

    if able(m):
        r = m
    else:
        l = m

print (r)
