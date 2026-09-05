def examA():
    S = SI()
    N = len(S)
    if N<26:
        d = defaultdict(bool)
        for s in S:
            d[s] = True
        for a in alphabet:
            if not d[a]:
                ans = S + a
                print(ans)
                return
    keep = []
    for i in range(N-1)[::-1]:
        keep.append(S[i+1])
        if S[i]<S[i+1]:
            break
    #print(keep)
    n = len(keep)
    c = "zz"
    for s in keep:
        if s>S[(N-n-1)]:
            c = min(c,s)
    if c=="zz":
        print(-1)
        return
    ans = S[:(N-n-1)] + c
    print(ans)
    return

def examB():
    N = I()
    if N==3:
        print("2 5 63")
        return
    if N%2==0:
        ans = [2, 4, 3, 9]
        now = 4
        cur = 10
    else:
        ans = [2, 4, 3, 9]
        now = 4
        cur = 10
    while(cur<=30000):
        if N-1<=now:
            break
        ans.append(cur)
        ans.append(cur-2)
        cur += 6; now += 2
    cur = 21
    while(cur<=30000):
        if N-1<=now:
            break
        ans.append(cur)
        ans.append(cur-6)
        cur += 12; now += 2
    for i in range(N-now):
        cur = (i+1)*6
        ans.append(cur)
    print(" ".join(map(str,ans)))
    return

def examC():
    N = I()
    A = LI()
    B = LI()
    C = max(A)
    ans = 0
    for _ in range(10**4):
        cur = 0
        Looking at the problem description and the code structure, I need to understand what `examC()` is supposed to do.

        The problem is about transforming array A to array B using operations where we choose a positive integer `cur`, and for each index i, if A[i] is not divisible by `cur` and the remainder of A[i] divided by `cur` is greater than twice B[i], we replace A[i] with A[i] modulo `cur`. The operation is performed exactly `cur` times, and we want the minimum total number of operations.

        Looking at the code structure:
        - It reads N, A, B
        - It has a loop that runs up to 10^4 times
        - Inside the loop, it sets `cur = 0` and then has a `[MASK]` placeholder
        - Then it checks if `cur == 0` to break
        - Then it applies the transformation for each element
        - It adds `pow(2,cur)` to the answer

        The key insight is that `cur` should be set to some value in the `[MASK]` section. Since the operation is performed exactly `cur` times, and we want to minimize total operations, we should try different values of `cur` optimally.

        Looking at the transformation condition: if A[i] is not divisible by `cur` and A[i] % cur > 2 * B[i], then A[i] = A[i] % cur.

        For the operation to be meaningful, `cur` should be chosen such that it helps reduce A[i] towards B[i]. A natural approach is to try `cur` values starting from some minimum, or perhaps `cur` should be set to the maximum possible value that can help.

        But looking more carefully at the loop structure and the fact that it breaks when `cur == 0`, it seems like `cur` should be computed based on the current state of arrays A and B.

        A common technique in such problems is to find the maximum value that can be used for the operation. Given the condition involves `A[i] % cur > 2 * B[i]`, and we want to apply the modulo operation, `cur` should be greater than `B[i]` (since remainder must be less than divisor).

        Looking at the problem again: the operation is performed exactly `cur` times. This suggests that `cur` is both the divisor and the number of times the operation is applied.

        The most logical thing for `[MASK]` would be to compute the next `cur` value to try. Since we want minimum operations, we should try smaller `cur` values first, but the problem is complex.

        Wait, looking at the code more carefully: the loop runs `for _ in range(10**4)`, and inside it sets `cur = 0`, then does `[MASK]`, then checks if `cur == 0` to break. So `[MASK]` should set `cur` to some positive integer.

        Given the problem is about array transformation and the goal is to make A equal to B, a reasonable approach would be to find the maximum value among elements that need transformation, or compute a suitable `cur` based on the differences between A and B.

        But looking at the transformation condition: `A[i] % cur > 2 * B[i]`. For this to be possible, we need `cur > 2 * B[i]` (since remainder is less than divisor, so if `cur <= 2 * B[i]`, then `A[i] % cur < cur <= 2 * B[i]`, so the condition can't be satisfied).

        So `cur` should be greater than `2 * max(B)` to be useful for all elements.

        However, the code has `ans += pow(2,cur)`, which suggests `cur` is small (since 2^cur grows fast).

        Let me reconsider: maybe `cur` should be set to the maximum value of `A[i]` or something similar.

        Actually, looking at the problem statement again: "The operation is performed exactly cur times." This is ambiguous. It might mean that in each iteration of the outer loop, we choose a value `cur` and perform the operation once (not `cur` times).

        Given the code structure and the fact that it breaks when `cur == 0`, and adds `pow(2,cur)` to the answer, I think the intended logic is to find the maximum possible `cur` that can be used to transform the array.

        A common approach in such problems is to try `cur` values from high to low, or find the maximum value that satisfies certain conditions.

        Given the constraints and the code structure, the most logical fill for `[MASK]` would be to compute a suitable `cur` value based on the current state of A and B.

        Looking at the transformation condition again: we want to apply modulo operations to reduce A[i] to B[i]. A natural choice for `cur`
        if cur==0:
            break
        #print(A,cur)
        #input()
        for i in range(N):
            if A[i]%cur==B[i] or A[i]%cur>B[i]*2:
                A[i] %= cur
        ans += pow(2,cur)
    for i in range(N):
        if A[i]!=B[i]:
            while(True):
                pass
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

import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LFI(): return list(map(float,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examC()

"""

"""
