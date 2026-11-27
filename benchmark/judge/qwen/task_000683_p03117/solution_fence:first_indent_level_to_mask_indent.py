#!usr/bin/env python3
from collections import defaultdict
from heapq import heappush, heappop
import math
import bisect
import random
def LI(): return list(map(int, input().split()))
def I(): return int(input())
def LS(): return input().split()
def S(): return list(input())
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
mod = 1000000007

#A
"""
n,k = LI()
a = LI()
if min(a) <= k:
    print(-1)
else:
    ans = []
    while max(a) > 0:
        for i in range(n):
            if a[i] > 0:
                a[i] -= 1
                ans.append(i+1)
    print(len(ans))
    for i in range(len(ans)-1):
        print(ans[i],end = " ")
    print(ans[-1])
"""

#B
"""
n = I()
q = I()
"""
#C1

#C2

#D
def f(n):
    return n*(n+1)//2
r,b = LI()
ans = 0
for i in range(1,1500000):
    r -= f(i)
    b -= f(i)
    if r < 0 or b < 0:
        r += f(i)
        b += f(i)
        break
    ans += i+1
a = max(r,b)
c = min(r,b)
Looking at this problem, I need to understand what's happening:

1. We have R red balls and B blue balls
2. We want to distribute them into K boxes such that:
   - No box is empty (each box has at least one ball)
   - No two boxes are identical (each box has unique (red_count, blue_count) pair)
   - All balls are used

The goal is to maximize K.

From the code structure, I can see the approach:
- The loop tries values of `i` from 1 to 1,500,000
- For each `i`, it subtracts `f(i) = i*(i+1)//2` from both `r` and `b`
- This suggests they're trying to use boxes with (red, blue) counts that form some pattern
- The `ans += i+1` suggests they're adding `i+1` boxes at each step

The pattern `f(i) = i*(i+1)//2` is the sum of first `i` natural numbers, which suggests they're trying to use boxes with red counts 1,2,...,i and blue counts 1,2,...,i, but that would use `f(i)` red balls and `f(i)` blue balls.

However, since we want to maximize the number of distinct boxes, the optimal strategy is to use boxes with the smallest possible total balls while keeping them distinct.

The most efficient way to create many distinct non-empty boxes is to use boxes with (1,0), (0,1), (1,1), (2,0), (0,2), (2,1), (1,2), (2,2), (3,0), etc. - essentially all pairs (r,b) where r≥0, b≥0, r+b≥1, sorted by r+b.

But looking at the code pattern, it seems they're using a different approach: they're trying to use boxes where both red and blue counts are from 1 to i, which gives i² boxes, but the code uses `ans += i+1`, which doesn't match.

Wait, let me reconsider. The code subtracts `f(i)` from both r and b, and `f(i) = i*(i+1)//2`. This suggests they're using boxes with red counts 1,2,...,i and blue counts 1,2,...,i, but that would require `f(i)` red and `f(i)` blue balls, and would give `i` boxes (one for each pair (j,j) for j=1 to i).

But `ans += i+1` suggests they're adding `i+1` boxes per iteration.

Actually, looking more carefully, this seems to be trying to use boxes with red counts 0,1,2,...,i and blue counts i,i-1,...,0 or some similar pattern that uses `f(i)` of each color.

The most likely interpretation is that they're trying to use boxes where the red counts are 1,2,...,i and blue counts are 1,2,...,i, but that only gives i boxes, not i+1.

Let me think about the optimal strategy differently. To maximize the number of distinct boxes, we want to use boxes with the smallest possible total balls. The boxes with smallest totals are:
- Total 1: (1,0), (0,1) → 2 boxes
- Total 2: (2,0), (1,1), (0,2) → 3 boxes
- Total 3: (3,0), (2,1), (1,2), (0,3) → 4 boxes
- ...
- Total t: t+1 boxes

So up to total t, we have 2+3+...+(t+1) = f(t+1) - 1 = (t+1)(t+2)/2 - 1 boxes.

But we need to check if we have enough red and blue balls.

Actually, the sum of red balls used up to total t would be: for each total s from 1 to t, the red counts are 0,1,...,s, so sum of red = 0+1+...+s = f(s). So total red used = f(1)+f(2)+...+f(t) = t(t+1)(t+2)/6.

Similarly for blue balls.

But the code uses `f(i) = i*(i+1)//2` and subtracts it from both r and b, which suggests a different pattern.

Looking at the sample: R=8, B=3, answer=5.

Let's see what 5 boxes could be:
- (1,0), (0,1), (1,1), (2,0), (4,1) → red: 1+0+1+2+4=8, blue: 0+1+1+0+1=3 ✓
- Or (1,0), (0,1), (2,0), (1,1), (4,1) same thing

The pattern might be using boxes where red counts are 1,2,3,... and blue counts are 0,1,2,... but arranged to minimize usage.

Actually, the optimal strategy is to use boxes with (r, b) where r ≥ 1, b ≥ 0 and r+b is minimized, or r ≥ 0, b ≥ 1 and r+b is minimized.

The most efficient way is to use boxes with red counts 1,2,3,...,k and blue counts 0,1,2,...,k-1 (or vice versa), which uses f(k) red balls and f(k-1) blue balls.

For the sample: k=5, red needed = 1+2+3+4+5 = 15, but we only have 8.

Alternative: use boxes (1,0), (0,1), (1,1), (2,0), (2,1) → red: 1+0+1+2+2=6, blue: 0+1+1+0+1=3. That's only 6 red, we have 8.

Add (2,2) → red: 6+2=8, blue: 3+2=5, but we only have 3 blue.

Let me try: (1,0), (0,1), (1,1), (2,0), (4,1) as before: red=8, blue=3.

The pattern here is red counts: 1,0,1,2,4 and blue counts: 0,1,1,0,1.

Looking back at the code, after the loop breaks, we have remaining `r` and `b`, and then there's a `[MASK]` before `print(ans)`.

Given that `a = max(r,b)` and `c = min(r,b)`, the missing code likely does something with these remaining balls.

The most logical thing is to see how many additional boxes we can create with the remaining balls. Since we want distinct boxes, and we've already used boxes with certain (r,b) pairs, we need to see what's left.

But given the pattern in the loop (subtracting f(i) from both), it seems they're trying to use boxes where the red counts are 1,2,...,i and blue counts are 1,2,...,i, but that would use f(i) of each and give i boxes, not i+1.

Wait, maybe it's boxes with (1,0), (2,0), ..., (i,0), (0,1), (0,2), ..., (0,i), (1,1), (2,2), ..., (i-1,i-1) or something like that.

Actually, let me think about the maximum K. The minimum number of balls needed for K distinct non-empty boxes is achieved by using the K boxes with smallest total balls: (1,0), (0,1), (1,1), (2,0), (0,2), (2,1), (1,2), (2,2), (3,0), etc.

The total balls used for K boxes is minimized when we use the K smallest (r+b) values.

The number of boxes with total ≤ t is 1+2+...+(t+1) = f(t+1) = (t+1)(t+2)/2.

So for K boxes, we need t such that f(t+1) ≥ K, i.e., t ≈ sqrt(2K).

But we also need enough red and blue balls.

The minimum red balls needed for K boxes: if we use boxes with red counts 0,1,2,... and blue counts 0,1,2,..., the sum of red counts for the K smallest boxes.

This is getting complex. Let me look at the sample again: R=8, B=3, K=5.

The code loops with i from 1, subtracting f(i) from both r and b, and adding i+1 to ans.

For i=1: f(1)=1, r=8-1=7, b=3-1=2, ans=0+2=2
For i=2: f(2)=3, r=7-3=4, b=2-3=-1 → break

So after loop: r=4+3=7, b=2+3=5? No, the code does `r += f(i)` and `b
print(ans)
#E

#F

#G

#H

#I

#J

#K

#L

#M

#N

#O

#P

#Q

#R

#S

#T
