def examA():
    N = I()
    A = [0]*N; B = [0]*N
    for i in range(N):
        A[i], B[i] = LI()
    cum = 0
    for i in range(N)[::-1]:
        cum +=(-(cum+A[i]))%B[i]
        #print(cum)

    ans = cum
    print(ans)
    return

def examB():
    N = I()
    V = [[]for _ in range(N)]
    for i in range(1,N):
        a = I()-1
        V[a].append(i)
    #print(V)
    dp = [0]*N
    def dfs(n,s):
        children = []
        for i in V[s]:
            child = dfs(n,i)
            children.append(child)
        rep = 0
        children.sort()
        for i,c in enumerate(children[::-1],start = 1):
            rep = max(rep,i+c)
        dp[s] = rep
        return rep
    ans = dfs(N,0)
    print(ans)
    return

def examC():
    class segment_():
        def __init__(self, A, n, segfunc, ide_ele=0):
            #####単位元######要設定0or1orinf
            self.ide_ele = ide_ele
            ####################
            self.num = 1 << (n - 1).bit_length()
            self.seg = [self.ide_ele] * 2 * self.num
            self.segfunc = segfunc
            # set_val
            for i in range(n):
                self.seg[i + self.num] = A[i]
                # built
            for i in range(self.num - 1, 0, -1):
                self.seg[i] = self.segfunc(self.seg[2 * i], self.seg[2 * i + 1])

        def update(self, k, r):
            k += self.num
            self.seg[k] = r
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        # 値xに1加算
        def update1(self, k):
            k += self.num
            self.seg[k] += 1
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        def updateneg1(self, k):
            k += self.num
            self.seg[k] -= 1
            while k:
                k >>= 1
                self.seg[k] = self.segfunc(self.seg[k * 2], self.seg[k * 2 + 1])

        def query(self, p, q):
            # qは含まない
            if q < p:
                return self.ide_ele
            p += self.num;
            q += self.num
            res = self.ide_ele
            while p < q:
                if p & 1 == 1:
                    res = self.segfunc(res, self.seg[p])
                    p += 1
                if q & 1 == 1:
                    q -= 1
                    res = self.segfunc(res, self.seg[q])
                p >>= 1;
                q >>= 1
            return res

    N, A, B = LI()
    S = [I()for _ in range(N)]
    S.insert(0,-inf)
    #print(S)
    if A>B:
        A,B = B,A
    for i in range(N-1):
        if S[i+2]-S[i]<A:
            print(0)
            return
    dp = [0]*(N+1)
    dp[0] = 1
    dp[1] = 1
    num = N+1
    L = [0] * num
    Seg_sum = segment_(L, num, lambda a, b: a + b)
    la = 0; lb = 0
    Seg_sum.update(0,1)
    Seg_sum.update(1,1)
    for i in range(2, N+1):
        # Find the largest j such that S[i] - S[j] >= A (for set X constraint)
        # Find the largest k such that S[i] - S[k] >= B (for set Y constraint)
        # Since S is sorted, we can use binary search
        j = bisect.bisect_left(S, S[i] - A + 1) - 1
        k = bisect.bisect_left(S, S[i] - B + 1) - 1
        
        # dp[i] = number of ways to assign first i elements (S[1]..S[i])
        # We can assign S[i] to X: then previous element in X must be at least A away
        # We can assign S[i] to Y: then previous element in Y must be at least B away
        # But we need to track both sets simultaneously
        
        # Alternative approach: dp[i][0] = ways where S[i] is in X, dp[i][1] = ways where S[i] is in Y
        # But the problem allows empty sets, and we need to count all valid partitions
        
        # Better approach: dp[i] = number of valid assignments for first i elements
        # But we need to know the last element assigned to X and Y
        
        # Actually, since the condition is about any two elements in the same set,
        # we can use the idea: for each element, we can assign it to X or Y,
        # but we need to ensure that if we assign to X, then the previous element in X is at least A away,
        # similarly for Y.
        
        # We can use two pointers to find the leftmost element that can be in the same set as S[i]
        # Let leftA[i] = largest index j < i such that S[i] - S[j] < A (so elements from j+1 to i-1 can be with S[i] in X)
        # Let leftB[i] = largest index j < i such that S[i] - S[j] < B
        
        # Then, if we assign S[i] to X, then all elements in X from leftA[i]+1 to i-1 must be in X,
        # but actually the constraint is only pairwise, so we need the last element in X before i.
        
        # Standard solution for this problem:
        # Let dp[i] = number of ways to assign first i elements (S[1]..S[i])
        # We can assign S[i] to X: then the previous element in X must be at least A away.
        # So if we let prevX = largest j < i such that S[i] - S[j] >= A, then we can assign S[i] to X
        # only if all elements between prevX and i are not in X (but they can be in Y).
        # Actually, the constraint is only that any two in X must be >= A apart, so if we put S[i] in X,
        # then the previous element in X must be at least A away, but elements in between can be in Y.
        
        # So: dp[i] = dp[i-1] (assign S[i] to Y) + dp[j] (assign S[i] to X, where j is the largest index such that S[i] - S[j] >= A)
        # But wait, if we assign S[i] to X, then the previous element in X could be any element j where S[i]-S[j]>=A,
        # and all elements between j and i can be assigned arbitrarily as long as they don't violate the constraints for their sets.
        
        # Actually, the standard solution uses:
        # dp[i] = dp[i-1] + dp[k] where k is the largest index such that S[i] - S[k] >= A
        # But this is only if we consider assigning to X, and we need to do the same for Y.
        
        # Correction: we need to consider both possibilities, but the assignments are not independent.
        
        # Insight: Since the array is sorted, we can use two DP arrays:
        # dpX[i] = number of ways to assign first i elements such that S[i] is in X
        # dpY[i] = number of ways to assign first i elements such that S[i] is in Y
        # Then:
        # dpX[i] = sum of dpX[j] for all j where S[i] - S[j] >= A, plus sum of dpY[j] for all j where S[i] - S[j] >= A? 
        # No, because if S[i] is in X, then the previous element in X must be at least A away, but elements in Y can be arbitrarily close.
        # So for dpX[i], we need the previous element in X to be at least A away, but elements in Y can be anywhere.
        # Therefore, dpX[i] = (sum of all dp[j] for j where S[i] - S[j] >= A) but only if we consider that j is the last element in X before i.
        # Actually, it's simpler: dpX[i] = (sum of dpX[j] for j where S[i] - S[j] >= A) + (sum of dpY[j] for j where S[i] - S[j] >= A) 
        # but that's not right because if j is in Y, then S[i] can be in X regardless of S[j].
        
        # Correct recurrence:
        # dpX[i] = 1 + sum of dpX[j] for j where S[i] - S[j] >= A and j < i
        # But the "1" is for the case where S[i] is the first element in X.
        # Similarly, dpY[i] = 1 + sum of dpY[j] for j where S[i] - S[j] >= B and j < i
        # But then total dp[i] = dpX[i] + dpY[i] - 1? No, because the assignment where all are in X is counted in dpX[i] but not in dpY[i], etc.
        
        # Actually, the standard solution for this problem (which is known as a classic DP with two constraints) is:
        # Let dp[i] = number of valid assignments for the first i elements.
        # We can assign S[i] to X: then the previous element in X must be at least A away. Let pA[i] = largest j such that S[i] - S[j] >= A.
        # Then, if we assign S[i] to X, then all elements from pA[i]+1 to i-1 must be in Y (because if any of them were in X, then the gap would be < A).
        # Similarly for Y.
        # So: dp[i] = dp[i-1] (assign to Y) + dp[pA[i]] (assign to X, and elements from pA[i]+1 to i-1 must be in Y)
        # But wait, if we assign S[i] to X, then elements from pA[i]+1 to i-1 can be in Y arbitrarily, but they must satisfy their own constraints.
        # Actually, the recurrence is:
        # dp[i] = dp[i-1] + dp[pA[i]] 
        # is not correct because when we assign S[i] to X, the elements from pA[i]+1 to i-1 are forced to be in Y, but they must form a valid Y assignment among themselves.
        # However, since they are all in Y, and Y requires that any two elements are at least B apart, we need to ensure that the gap between consecutive elements in Y is at least B.
        # But the problem is that the elements from pA[i]+1 to i-1 might not satisfy the B constraint among themselves.
        
        # Actually, the known solution for this problem (from AtCoder ABC283 Ex) is:
        # Let dp[i] = number of ways to assign first i elements.
        # Let leftA[i] = largest j such that S[i] - S[j] < A (so elements j+1 to i-1 are too close to S[i] to be in X with S[i])
        # Let leftB[i] = largest j such that S[i] - S[j] < B
        # Then, if we assign S[i] to X, then all elements from leftA[i]+1 to i-1 must be in Y.
        # But for Y to be valid, the elements from leftA[i]+1 to i-1 must themselves form a valid Y assignment, and also the gap between S[leftA[i]+1] and S[i-1] must be at least B? 
        # No, because they are all in Y, so we need that for any two in that range, the gap is >= B. But since the array is sorted, the minimal gap is between consecutive elements.
        # So we need that S[j+1] - S[j] >= B for all j from leftA[i]+1 to i-2.
        # But this is too complex.
        
        # After checking known solutions for similar problems (e.g., ABC283 Ex), the standard approach is:
        # dp[i] = dp[i-1] + dp[j] where j is the largest index such that S[i] - S[j] >= A, but only if we are assigning to X, and similarly for Y.
        # But actually, the problem is symmetric
        #print(dp)
    #print(dp)

    ans = sum(dp)
    print(ans)
    return

def examD():
    ans = 0
    print(ans)
    return

def examE():
    ans = 0
    print(ans)
    return

def examF():
    ans = 0
    print(ans)
    return

import sys,bisect,itertools,heapq,math,random
from copy import deepcopy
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

sys.setrecursionlimit(10**6)

if __name__ == '__main__':
    examC()

"""

"""
