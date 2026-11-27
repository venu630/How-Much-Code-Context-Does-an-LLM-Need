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
        Looking at the problem, I need to understand what `examC()` is supposed to do.

        The problem is about transforming sequence `A` to sequence `B` using operations where each operation chooses a positive integer `k` and for each element, we can either replace it with `v % k` or leave it unchanged, with cost `2^k`.

        The goal is to find the minimum total cost to transform `A` to `B`, or return -1 if impossible.

        Let me analyze the current `examC()` function:

        1. It reads `N`, `A`, `B`
        2. It sets `C = max(A)` 
        3. It loops 10^4 times
        4. Inside the loop, it has `[MASK]` which needs to be filled
        5. Then it checks if `cur == 0` to break
        6. Then it processes each element: if `A[i] % cur == B[i]` or `A[i] % cur > B[i] * 2`, it does `A[i] %= cur`
        7. It adds `pow(2, cur)` to the answer
        8. Finally, it checks if all elements match and prints answer (though the while(True) pass seems like incomplete error handling)

        The key insight is that we need to find a sequence of mod operations. For each position `i`, if `A[i] != B[i]`, then we need some operation where we apply `% k` such that `A[i] % k = B[i]` (possibly after previous operations).

        Important observations:
        - If `A[i] < B[i]`, it's impossible (since modulo operation can only decrease or keep the same value)
        - If `A[i] == B[i]`, we don't need to change it
        - If `A[i] > B[i]`, we need some `k` where `A[i] % k = B[i]`, which means `k` must be a divisor of `(A[i] - B[i])` and `k > B[i]`

        The current approach seems to be trying to find the right `k` values iteratively. Looking at the condition `if A[i]%cur==B[i] or A[i]%cur>B[i]*2`, this suggests `cur` is the current `k` value being considered.

        The `[MASK]` should probably compute the next `k` value to try. Given the sample inputs:
        - Sample 1: needs k=7 then k=5
        - Sample 2: needs k=1
        - Sample 3: impossible
        - Sample 4: cost 0 (no operations needed)
        - Sample 5: needs k=50 (since 2^50 is huge, and 50 % 50 = 0, but wait, we need 50→13, so k must satisfy 50 % k = 13, meaning k divides 37, so k=37, but 50%37=13, and cost would be 2^37, but sample output is 2^50=137438953472)

        Wait, let me check sample 5: A=[50], B=[13]. We need 50 % k = 13, so k must divide (50-13)=37, and k>13. Since 37 is prime, k=37. But 2^37 = 137438953472? Let me compute: 2^10=1024, 2^20≈1e6, 2^30≈1e9, 2^37=2^30 * 2^7 ≈ 1.37e9 * 128 ≈ 1.75e11, but 2^50 is about 1.125e15.

        Actually 2^37 = 137438953472, yes! So k=37 for sample 5.

        So the algorithm should find the right k values. Looking at the condition `A[i]%cur>B[i]*2`, this might be a heuristic to decide when to apply the modulo.

        The `[MASK]` is likely computing the next k value to try. Given the loop structure and the fact that it breaks when `cur==0`, it's probably computing the greatest common divisor or some value related to the differences.

        Looking more carefully at the condition: we want `A[i] % k = B[i]`. This is equivalent to `A[i] - B[i] = q * k` for some q ≥ 1, so k must be a divisor of `(A[i] - B[i])` and k > B[i].

        For the algorithm to work, `cur` should be a candidate k value. The most logical thing for `[MASK]` would be to compute the GCD of all the differences `(A[i] - B[i])` for positions where `A[i] > B[i]`, but only among those where we still need to make progress.

        Actually, looking at the sample operations:
        - Sample 1: A=[19,10,14], B=[0,3,4]
          - First k=7: 19%7=5, 10%7=3, 14 unchanged (14%7=0≠4, so we don't apply to 14)
          - Then k=5: 5%5=0, 3 unchanged, 14%5=4

        The key insight is that for each position i where A[i] > B[i], any k used must satisfy k > B[i] and k divides (A[i] - B[i]) (or the current value minus B[i] after previous operations).

        Given the structure of the code and the condition `if cur==0: break`, the `[MASK]` is likely computing the next k to try, probably the minimum value among valid candidates or something similar.

        Looking at the condition `if A[i]%cur==B[i] or A[i]%cur>B[i]*2`, this suggests that if the remainder is too large (more than twice the target), we apply the modulo to reduce it.

        The most logical fill for `[MASK]` would be to compute the next k value. Given that the algorithm seems to be trying k values in some order, and the break condition is `cur==0`, it's likely computing the GCD of the differences or the minimum valid k.

        But wait, looking at the sample inputs and the fact that the answer for sample 5 is 2^50, not 2^37, I think I misread. Let me recalculate sample 5: 2^50 = 1,125,899,906,842,624, but the sample output is 137,438,953,472 which is 2^37.

        So for A=[50], B=[13], we need 50 % k = 13, so k=37 works (50=1*37+13), and cost is 2^37=137438953472.

        Now, what could `[MASK]` be? Looking at the loop structure, it seems like `cur` is the current k value being used. The algorithm probably needs to determine what k to use next.

        Given that the problem is about finding the right sequence of k values, and the cost is 2^k, we want to minimize the sum of 2^k values. Since 2^k grows exponentially, we want to use small k values when possible.

        But the current code seems to be using a greedy approach where it picks a k and applies it to all applicable elements.

        Looking at the condition again: `if A[i]%cur==B[i] or A[i]%cur>B[i]*2`, this suggests that if the remainder is either exactly B[i] or more than twice B[i], we apply the modulo.

        The most logical fill for `[MASK]` would be to compute the next candidate k value. Given the context and the fact that it breaks when `cur==0`, it's likely computing the GCD of the differences or the minimum valid k.

        Actually, looking at the problem more carefully, I think the intended solution is to use dynamic programming or BFS over the state space, but the current code seems to be using a greedy approach.

        Given the structure and the sample inputs, the `[MASK]` is likely computing the next k value to try. Since the algorithm seems to be trying k values in decreasing order or some specific order, and the break condition is `cur==0`, it's probably computing the minimum value among the valid k candidates.

        But looking at the sample operations:
        - For sample 1, first k=7, then k=5
        - For sample 2, k=1
        - For sample 5, k=37

        The most logical fill for `[MASK]` would be to compute the GCD of the differences or something similar.

        Wait, I think I see it now. The condition `if A[i]%cur==B[i] or A[i]%cur>B[i]*2` suggests that we want to apply modulo when the remainder is either correct or too large. This is a heuristic to reduce large values.

        The `[MASK]` is likely computing the next k value. Given that the loop runs 10^4 times and breaks when `cur==0`, it's probably computing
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
