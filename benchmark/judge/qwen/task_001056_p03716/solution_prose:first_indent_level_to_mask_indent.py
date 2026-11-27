#from collections import deque,defaultdict
printn = lambda x: print(x,end='')
inn = lambda : int(input())
inl   = lambda: list(map(int, input().split()))
inm   = lambda:      map(int, input().split())
ins = lambda : input().strip()
DBG = True # and False
BIG = 10**18
R = 10**9 + 7

def ddprint(x):
  if DBG:
    print(x)


# # # # class Segtree # # # #

#      0
#   1     2
# 3   4  5  6
#       :
# leaf i - n-1+i
# parent   - (i-1)//2
# children - 2*i+1, 2*i+2

class Segtree:
    # modify UNIT and oper depending on the reduce operation

    #UNIT = 0  # sum/or:0 and:fff..f min:BIG max:-BIG gcd:0 lcm:1 ..

    #@classmethod
    #def oper(c,x,y):
    #    return x|y  # sum:+ or/and/min/max/gcd/lcm:(same)

    # call like this: sgt = Segtree(n, 0, lambda x,y: max(x,y))

    def __init__(s,l,unit,oper):
        s.unit = unit
        s.oper = oper
        s.n = 1
        while s.n<l:
            s.n *= 2
        s.ary = [s.unit for i in range(2*s.n-1)]

    def get(s,i):
        return s.ary[i+s.n-1]

    def set(s,i,v):
        k = i+s.n-1
        s.ary[k] = v
        while k>0:
            k = (k-1)//2
            s.ary[k] = s.oper( \
                        s.ary[2*k+1], s.ary[2*k+2])

    def setary(s,a):
        for i,v in enumerate(a):
            s.ary[i+s.n-1] = v
        for k in range(s.n-2,-1,-1):
            s.ary[k] = s.oper( \
                        s.ary[2*k+1], s.ary[2*k+2])

    def query(s,x,y):
        l = x+s.n-1
        r = y+s.n-1
        res = s.unit
        while l<r:
            if not l%2:
                res = s.oper(res,s.ary[l])
                l += 1
            if not r%2:
                r -= 1
                res = s.oper(res,s.ary[r])
            l >>= 1
            r >>= 1
        return res


# # # # class Segtree end # # # #
import heapq
n = inn()
a = inl()

lmax = a[:n]
lsum = sum(lmax)
heapq.heapify(lmax)

r = a[n:]
r = [(r[i],i) for i in range(2*n)]
r.sort()
rsum = sum([x[0] for x in r[:n]])
rmax = [BIG]*(2*n)
h = {}
for v,i in r[n:]:
    if v not in h:
        h[v] = []
    h[v].append(i)
    rmax[i] = v
sgt = Segtree(2*n,BIG,lambda x,y: min(x,y))
sgt.setary(rmax)

if False:
    ddprint(a)
    #ddprint(f"{n=} {lsum=} {rsum=}")
    ddprint(lmax)
    ddprint(rmax)
    ddprint(h)

mx = lsum - rsum
for i in range(n):
    # Consider removing the (n+i)-th element (0-indexed at position n+i in original array)
    # The first half of a' will be from indices 0 to n+i-1 (excluding some N elements)
    # The second half will be from indices n+i to 3N-1
    
    # We want to maximize: (sum of first N elements in a') - (sum of last N elements in a')
    # Let's think: we're going to try to keep the largest possible elements in the first half
    # and smallest possible elements in the second half
    
    # Current state: 
    # lmax is a max-heap (using min-heap with negatives) of the first n elements we're keeping
    # But wait, the code uses heapq which is min-heap, so lmax is actually storing negatives?
    # Let me check: no, the code just heapifies lmax directly, so it's a min-heap of the first n elements
    
    # Actually, looking at the algorithm: 
    # We start with first n elements in lmax, and we want to keep the largest possible elements in the first half
    # So we should use a min-heap for the first half to track the smallest among the kept elements
    # When we consider moving an element from the "removable" zone to the first half, 
    # we can replace the smallest element in the first half if it's smaller than the new candidate
    
    # Similarly for the second half: we want the smallest elements, so we use a max-heap (or min-heap of negatives)
    # But the code uses rmax array and a segment tree for minimum queries
    
    # Let me re-analyze the approach:
    # The optimal solution will have the first N elements of a' coming from the first 2N elements of a (since we need to leave N elements for the second half)
    # And the last N elements of a' coming from the last 2N elements of a
    
    # So we can precompute:
    # For each possible split point k (where the first half ends at position k in original array, k from N-1 to 2N-1):
    #   - First half: choose N elements from a[0..k] with maximum sum
    #   - Second half: choose N elements from a[k+1..3N-1] with minimum sum
    
    # The code seems to be doing:
    # - lmax: min-heap of the first n elements (so the smallest is at root)
    # - lsum: sum of those first n elements
    # - Then for each position from n to 2*n-1, we consider adding a[i] to the first half
    #   and removing the smallest element from the first half if a[i] is larger
    
    # For the second half:
    # - rmax array: for each position i in [n, 3n-1], rmax[i] = the value of the largest element 
    #   that we might want to remove from the second half? Or the smallest element we can keep?
    # - Actually, rmax seems to be computed from sorting r = a[n:], taking the largest n elements 
    #   and storing their values at their original positions, and BIG elsewhere
    
    # Wait, let me trace the sample: N=2, a=[3,1,4,1,5,9]
    # lmax = a[:2] = [3,1], lsum=4, heapified to [1,3] (min-heap)
    # r = a[2:] = [4,1,5,9], r = [(4,0),(1,1),(5,2),(9,3)]
    # r sorted: [(1,1),(4,0),(5,2),(9,3)]
    # r[:n] = [(1,1),(4,0)] -> rsum = 1+4 = 5
    # r[n:] = [(5,2),(9,3)] -> h[5]=[2], h[9]=[3], rmax[2]=5, rmax[3]=9, rmax[0]=BIG, rmax[1]=BIG
    
    # Then the segment tree is built on rmax = [BIG, BIG, 5, 9]
    
    # The algorithm then iterates i from 0 to n-1 (i.e., 0,1)
    # For each i, it considers the element at position n+i (i.e., a[2], a[3] for i=0,1)
    
    # At i=0: consider a[2]=4
    #   We want to add 4 to the first half and remove the smallest from first half
    #   Current first half sum = 4, smallest = 1
    #   If we replace 1 with 4, new sum = 4 - 1 + 4 = 7
    #   But we also need to update the second half: the element we're "moving" from second half consideration
    #   Actually, when we include a[2] in the first half, we're effectively saying the split point is after index 2
    #   So the second half must be chosen from a[3:6] = [1,5,9]
    #   We want the minimum sum of N=2 elements from [1,5,9] -> 1+5=6
    #   Score = 7 - 6 = 1
    
    # How does the code compute the new second half sum?
    # It uses the segment tree to query the minimum sum? But rmax is storing values, not sums
    
    # Actually, looking more carefully: 
    # The rmax array seems to be storing for each position in the second half region (indices n to 3n-1), 
    # the value of the element if it's among the largest n elements in the second half region, else BIG.
    # Then the segment tree is for range minimum query.
    
    # But we need the sum of the smallest N elements in a[k+1..3N-1] for each k.
    
    # Alternative approach that matches the code:
    # Precompute for each possible split point k (from n-1 to 2n-1):
    #   left_sum[k] = maximum sum of N elements from a[0..k]
    #   right_sum[k] = minimum sum of N elements from a[k+1..3n-1]
    
    # The code seems to be computing:
    #   lsum: current maximum sum for first half when considering up to index n+i-1
    #   rsum: current minimum sum for second half when considering from index n+i
    
    # How to update when moving from i to i+1?
    # When we include a[n+i] in the first half, we might need to adjust the second half.
    
    # Let me look at the standard solution for this problem (it's a known ABC problem):
    # The standard approach is:
    #   left[i] = maximum sum of N elements from a[0..i] for i from N-1 to 2N-1
    #   right[i] = minimum sum of N elements from a[i..3N-1] for i from N to 2N
    #
    # Then answer = max(left[i] - right[i+1]) for i from N-1 to 2N-1
    
    # The code seems to be computing left_sum incrementally and right_sum incrementally.
    
    # For the first half:
    #   We start with the first N elements.
    #   Then for each new element a[n+i], we can choose to include it and exclude the smallest element 
    #   from the current first N elements if a[n+i] is larger.
    
    # For the second half:
    #   We start with the last 2N elements, and take the smallest N elements.
    #   Then as we move the boundary, we need to update which elements are in the second half.
    
    # Actually, looking at the initialization:
    #   lmax = a[:n], lsum = sum(lmax)
    #   r = a[n:], sorted, rsum = sum of smallest n elements in r (which is a[n:2n] if sorted)
    #   But wait, a[n:] has length 2n, so smallest n elements are a[n:n+n] in sorted order.
    
    # Then for i in range(n):
    #   We consider the element at position n+i (which is a[n+i])
    #   This element is currently in the "second half candidate" region.
    #   We want to move it to the first half region.
    
    #   Step 1: Update first half
    #       If a[n+i] > smallest in lmax, then replace smallest with a[n+i]
    #       lsum = lsum - smallest + a[n+i]
    #       Update lmax heap
    
    #   Step 2: Update second half
    #       The element a[n+i] is no longer available for the second half.
    #       But we need to check if a[n+i] was in the smallest n elements of the second half.
    #       If it was, we need to replace it with the next smallest element from the remaining.
    
    #   However, the code uses rmax and a segment tree. Let me see what the

print(mx)
