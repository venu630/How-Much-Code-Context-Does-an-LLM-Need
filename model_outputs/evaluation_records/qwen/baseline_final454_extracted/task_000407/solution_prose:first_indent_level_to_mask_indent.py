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
    # Remove the current left element from the heap
    removed = heapq.heappop(lmax)
    # Add the next element from the right part to the left part
    next_val = a[n + i]
    heapq.heappush(lmax, next_val)
    
    # Update lsum: subtract removed, add next_val
    lsum = lsum - removed + next_val
    
    # Find the minimum in the right part using segtree query for indices [i+1, 2*n-1]
    # But actually we need the maximum of the right part after removing the smallest n elements
    # Wait, let's reconsider the approach
    
    # Actually, the current rsum is the sum of the n smallest elements in the right part
    # But we need the sum of the n largest elements in the right part
    
    # Let me re-read the problem: "split it into two contiguous subarrays of equal length"
    # So left = a[0:n], right = a[n:2*n]
    # Then we need max of left subarray and max of right subarray? No, "sum of the maximum elements"
    
    # Wait, the problem says: "Calculate the difference between the sum of the maximum elements of the left subarray and the sum of the maximum elements of the right subarray"
    # This is ambiguous. But looking at the code, it seems they're trying to compute something else.
    
    # Looking at the code: lmax is a min-heap of the left part, and they're doing something with rmax and segtree.
    # Actually, rmax seems to be computed as: for each position, rmax[i] = the value of the (n+1)th largest element or something?
    
    # Let me reconsider: The problem likely means: 
    # For the left subarray (first n elements), find its maximum element.
    # For the right subarray (last n elements), find its maximum element.
    # Then compute: max(left) - max(right)
    
    # But the code has lsum = sum(lmax) which suggests sum of something.
    
    # Wait, re-reading: "split it into two contiguous subarrays of equal length" - so left = a[0:n], right = a[n:2*n]
    # Then "sum of the maximum elements" - this is confusing. Maybe it means: 
    # For each possible split? No, it says "split it into two contiguous subarrays of equal length" - one specific split.
    
    # Looking at the code more carefully:
    # lmax is a min-heap of the left part (first n elements)
    # lsum = sum(lmax) - but lmax is a heap, not the sum of elements
    # Actually, lsum = sum(a[:n]) initially
    
    # Then they sort r = a[n:] and take the n largest elements for rsum? No, r[n:] gives the n largest after sorting ascending.
    # r.sort() makes r ascending, so r[n:] are the n largest elements.
    # But they do rsum = sum([x[0] for x in r[:n]]) which is the n smallest.
    
    # This suggests they're computing: sum of left part - sum of n smallest in right part?
    # But the problem says "sum of the maximum elements"
    
    # Let me look at the segtree part: rmax is set to BIG initially, then for v,i in r[n:]: rmax[i] = v
    # r[n:] are the n largest elements in the right part, so rmax[i] = the value of the element if it's among the n largest, else BIG.
    # Then segtree is built for range minimum query on rmax.
    
    # The idea might be: for the right part, we want to find the minimum among the n largest elements.
    # But the problem says "sum of the maximum elements" - plural.
    
    # Wait, maybe the problem is: 
    # Split the array into two contiguous subarrays of equal length (so left = a[0:n], right = a[n:2*n])
    # Then, for the left subarray, take its maximum element.
    # For the right subarray, take its maximum element.
    # Then compute: max(left) - max(right)
    
    # But the code has loops and heap operations, suggesting it's doing something iterative.
    
    # Actually, re-reading the problem statement again: it says "split it into two contiguous subarrays of equal length" - 
    # but maybe it means all possible splits? No, the input is 2n integers, so one array of size 2n, split into two of size n each.
    
    # Given the code structure,

print(mx)
