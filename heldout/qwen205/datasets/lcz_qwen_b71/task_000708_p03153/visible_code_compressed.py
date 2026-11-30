from collections import deque
import sys
#sys.setrecursionlimit(200000)
input = sys.stdin.readline
#n = int(input())
n,d = map(int,input().split())
a = list(map(int,input().split()))
ans = 0
kore = []


class UnionFind():

# ... 



 
    def union(self,x,y):
        s1 = self.find(x)
        s2 = self.find(y)
        [MASK]
        return True

N0 = 2**(n).bit_length()
INF = (2**31-1)
data = [[INF]*2 for i in range(2*N0)]
data2 = [[INF]*2 for i in range(2*N0)]

# ... 




def query2(l, r):

    L = l + N0; R = r + N0
    s = [INF,INF]
    while L < R:
        if R & 1:
            R -= 1
            if s[0] > data2[R-1][0]:
                s = data2[R-1]
 

        if L & 1:
            if s[0] > data2[L-1][0]:
                s = data2[L-1]
            L += 1
        L >>= 1; R >>= 1
    return s
b = []

for i in range(n):
    b.append([a[i],i])
b.sort()
kimeta = UnionFind(n)

    # ... 