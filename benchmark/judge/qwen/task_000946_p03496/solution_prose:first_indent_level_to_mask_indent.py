#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n,a,b = LI()
    print(min(n*a,b))
    return

#B
def B():
    s = S()
    print(s.count("1"))
    return

#C
def C():
    n = list(map(int, S()))
    k = 0
    s = sum(n)
    for i in range(len(n)):
        k *= 10
        k += n[i]
    if k%s == 0:
        print("Yes")
    else:
        print("No")
    return

#D
def D():
    n = I()
    a = LI()
    ans = float("inf")
    for i in range(n):
        m = 0
        while a[i]%2 == 0:
            m += 1
            a[i] //= 2
        ans = min(m,ans)
    print(ans)
    return

#E
def E():
    n = I()
    f = LIR(n)
    p = LIR(n)

    return

#F
def F():
    n,k = LI()
    a = LI()
    d = defaultdict(int)
    for i in a:
        d[i] += 1
    d = list(d.values())
    d.sort()
    ans = 0
    for i in range(len(d)-k):
        ans += d[i]
    print(ans)
    return

#G
def G():
    n,c = LI()
    ch = LIR(n)
    T = [[0 for i in range(100002)] for j in range(c+1)]
    for s,t,cha in ch:
        T[cha-1][s] += 1
        T[cha-1][t+1] -= 1
    for i in range(c):
        for j in range(100000):
            T[i][j+1] += T[i][j]
            if T[i][j] >= 1:
                T[i][j] = 1
    ans = 0
    for i in range(100001):
        m = 0
        for j in range(c+1):
            m += T[j][i]
        ans = max(m,ans)
    print(ans)
    return

#H
def H():
    n = I()
    a = LI()
    ma = a.index(max(a))
    mi = a.index(min(a))
    ans = []
    # Make all elements non-negative by adding the maximum element to all negative elements
    # Then make the sequence non-decreasing by propagating the maximum from left to right
    max_val = max(a)
    # First pass: make all elements >= 0
    for i in range(n):
        if a[i] < 0:
            ans.append((ma+1, i+1))
            a[i] += max_val
    
    # Second pass: make the sequence non-decreasing
    for i in range(1, n):
        if a[i] < a[i-1]:
            # Add the previous element to current element until it's >= previous
            # But we need to do it in bounded steps (<= 2N total)
            # Instead, we can add the maximum element (which is now at least as large as any previous)
            # Since all elements are non-negative and we have max_val at position ma,
            # we can use the maximum element to boost current element
            # But simpler: add the previous element to current element multiple times
            # However, to stay within 2N operations, we can do:
            # If a[i] < a[i-1], add a[i-1] to a[i] enough times to make it >= a[i-1]
            # But worst case this could take many operations.
            
            # Better approach: 
            # Since we want to stay within 2N operations, we can do:
            # 1. Make all elements equal to the maximum (using at most N operations)
            # 2. Then make non-decreasing by propagating from left to right
            
            # Actually, let's use a standard solution:
            # Step 1: Find the maximum element and its index
            # Step 2: Add the maximum element to all negative elements (at most N operations)
            # Step 3: Now all elements are non-negative. Then for i from 1 to n-1:
            #         if a[i] < a[i-1], add a[i-1] to a[i] (but this might take many operations)
            
            # Alternative standard solution for this problem:
            # - If the maximum is at the end, make all elements non-negative by adding max to negatives
            # - Then make the array non-decreasing by doing: for i from 1 to n-1, if a[i] < a[i-1], 
            #   add a[i-1] to a[i] (but this could be many operations)
            
            # Actually, there's a known solution:
            # 1. Find the index of the maximum element, say mx_idx
            # 2. For i from 1 to n:
            #    if i != mx_idx and a[i] < 0, do operation (mx_idx+1, i+1)
            # 3. Now all elements are non-negative
            # 4. For i from 2 to n:
            #    while a[i] < a[i-1]:
            #        do operation (i-1, i)
            #        a[i] += a[i-1]
            # But step 4 might exceed 2N operations.
            
            # Better approach that guarantees <= 2N operations:
            # - Make all elements equal to the maximum (by adding max to each element that's not max)
            #   This takes at most N-1 operations
            # - Then the array is constant, hence non-decreasing
            
            # But wait: if we add max to each element, we need to be careful not to change the max itself.
            # So: for each i != mx_idx, do (mx_idx+1, i+1) once. Now all elements are >= max, and the max element remains max.
            # Actually, after adding max to all others, the other elements become a[i] + max >= max (since a[i] >= 0 after step 1? Not necessarily if a[i] was negative and we didn't fix it yet).
            
            # Let's follow the known solution from AtCoder problems:
            # Solution: 
            # 1. Find the index of the maximum element, say mx_idx.
            # 2. For i in range(n):
            #      if a[i] < 0:
            #          do operation (mx_idx+1, i+1)
            # 3. Now all elements are non-negative.
            # 4. For i in range(1, n):
            #      if a[i] < a[i-1]:
            #          do operation (i, i+1) repeatedly until a[i] >= a[i-1]
            # But step 4 might take many operations.
            
            # Actually, there's a simpler solution that uses at most 2N operations:
            # - If the maximum is at the last position, then:
            #   * For i from 0 to n-2: if a[i] > a[i+1], add a[i] to a[i+1] (this makes a[i+1] >= a[i])
            # - But if the maximum is not at the end, we can move it to the end first.
            
            # Standard solution for this problem (from known editorial):
            # 1. Find the index of the maximum element, say mx_idx.
            # 2. For i from 0 to n-1:
            #      if i != mx_idx and a[i] < 0:
            #          do operation (mx_idx+1, i+1)
            # 3. Now all elements are non-negative.
            # 4. For i from 1 to n-1:
            #      if a[i] < a[i-1]:
            #          do operation (i, i+1)  # but this only adds once, might not be enough
            #
            # Actually, the known solution is:
            # - If the maximum is at position n (0-indexed n-1), then:
            #   for i from n-2 down to 0:
            #       while a[i] > a[i+1]:
            #           a[i+1] += a[i]
            #           record operation (i+1, i+2)
            # - But this might take many operations.
            #
            # Another known solution (from sample outputs):
            # Sample 1: [-2,5,-1] -> operations (2,3) then (3,3)
            #   After (2,3): [-2,5,4] -> then (3,3): [-2,5,8]
            # Sample 2: [-1,-3] -> (2,1): [-4,-3]
            #
            # Insight: We can make all elements non-negative first, then make the array non-decreasing by propagating from left to right.
            # But to bound the number of operations, we can do:
            # 1. Find the maximum element and its index.
            # 2. Add the maximum element to all negative elements (at most N operations).
            # 3. Now all elements are non-negative.
            # 4. For i from 1 to n-1:
            #      if a[i] < a[i-1]:
            #          # We need to make a[i] >= a[i-1]
            #          # Since all elements are non-negative, we can add a[i-1] to a[i] once, but that might not be enough if a[i-1] is large.
            #          # Instead, we can add the maximum element (which is at least as large as a[i-1]) to a[i] until it's >= a[i-1]
            #          # But we already used the max element to fix negatives, so the max element might have changed.
            #
            # Actually, the intended solution is:
            # - If the maximum is at the end, then for i from n-2 down to 0, if a[i] > a[i+1], add a[i] to a[i+1] (this makes a[i+1] >= a[i] and doesn't break previous elements)
            # - If the maximum is not at the end, first move the maximum to the end by adding it to itself repeatedly? No.
            #
            # Known solution from AtCoder ABC/ARC problems:
            # Solution: 
            #   Let mx = max(a), and let pos = index of mx.
            #   For i in range(n):
            #       if a[i] < 0:
            #           do operation (pos+1, i+1)
            #   Now all a[i] >= 0.
            #   Then, for i in range(1, n):
            #       if a[i] < a[i-1]:
            #           do operation (i, i+1)  # but this only adds once, so we need to do it multiple times? 
            #
            # But note: after step 2, all elements are non-negative, and the maximum element is still at least as large as any other element (since we only added positive values to others).
            # However, when we add a[i-1] to a[i], a[i] becomes larger, but a[i-1] remains the same.
            # So if a[i] < a[i-1], we can do: 
            #   while a[i] < a[i-1]:
            #       a[i] += a[i-1]
            #       record operation (i, i+1)
            # But worst-case, this could take many operations (e.g., a[i-1
    print(len(ans))
    for i in ans:
        print(*i)
    return

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    H()
