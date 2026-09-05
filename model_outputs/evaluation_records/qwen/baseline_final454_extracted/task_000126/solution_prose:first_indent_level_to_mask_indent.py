import os
import sys
from io import BytesIO, IOBase
# from collections import defaultdict as dd
# from collections import deque as dq
# import itertools as it
# from math import sqrt, log, log2
# from fractions import Fraction
# def primeFactors(n): 
#     ans = []
#     # Print the number of two's that divide n 
#     while n % 2 == 0: 
#         ans.append(2) 
#         n = n / 2
          
#     # n must be odd at this point 
#     # so a skip of 2 ( i = i + 2) can be used 
#     for i in range(3,int(sqrt(n))+1,2): 
          
#         # while i divides n , print i ad divide n 
#         while n % i== 0: 
#             ans.append(i)
#             n = n / i 
              
#     # Condition if n is a prime 
#     # number greater than 2 
#     if n > 2: 
#         ans.append(int(n))

#     return ans 

def main():
    k = int(input())
    arr = list(map(int, input().split()))
    total = sum(arr)
    
    # If total sum is 0, all elements must be 0 to be equal
    if total == 0:
        # Count non-zero elements - each needs to be eliminated
        non_zero = sum(1 for x in arr if x != 0)
        if non_zero == 0:
            print(0)
        else:
            # To make all zeros, we need to eliminate non-zero elements
            # Each operation can eliminate one non-zero element by adding it to another
            # But since sum is 0, we need pairs to cancel out
            # Minimum operations = number of non-zero elements - 1 if there are non-zero elements
            # However, if all are zero, 0 operations; if some non-zero, impossible to make all equal (except 0)
            # Actually, if sum is 0 and not all zero, we can make all zero only if we can pair them
            # But the operation is: select two elements, replace one with their sum
            # If we have [a, -a], operation gives [0, -a] or [a, 0], then next operation gives [0,0]
            # So for n non-zero elements with sum 0, we need n-1 operations
            print(non_zero - 1)
        return
    
    # For all elements to become equal to some value x, we need k*x = total, so x = total/k
    # x must be integer, so total must be divisible by k
    if total % k != 0:
        print(-1)
        return
    
    target = total // k
    
    # Count how many operations needed
    # We can think greedily: we want to make all elements equal to target
    # An operation combines two elements a and b into (a+b) and b (or a), so effectively we're moving values around
    # Key insight: the number of operations equals (k - number of connected components in a certain graph)
    # But simpler: we need to find how many elements are already at target, and how many operations to fix the rest
    
    # Alternate approach: 
    # Each operation reduces the number of elements by 0 (we still have k elements, but one changes)
    # Actually, we always have k elements - we replace one element with the sum, so count stays k
    # So we need to transform the array to all target
    
    # Consider: if we have a subset of elements that sum to target, we can combine them into one target element
    # But the operation is: pick two elements, replace one with their sum
    # This is equivalent to: we can build up sums incrementally
    
    # Important observation: 
    # The minimum number of operations is k minus the maximum number of elements that are already equal to target
    # But that's not quite right because we might need to create target values from combinations
    
    # Better approach: 
    # We need to form k copies of target. Since the total sum is k*target, this is possible iff we can partition
    # the array into k groups each summing to target, but actually we don't need partition - we can do sequential operations
    
    # Insight: Each operation preserves the total sum. To make all elements equal to target, we need to be able to 
    # "collect" values to form target values. The minimum operations is k minus the maximum number of disjoint subsets
    # that sum to target (but this is complex to compute)
    
    # However, note the operation: replace one element with the sum of two elements. This means:
    # - We can only increase values (if both positive) or decrease (if one negative), but generally we're moving toward target
    
    # Actually, there's a simpler solution:
    # Let's count how many elements are already target. For the rest, we need to fix them.
    # But consider: if we have an element a_i, to make it target, we might need to add (target - a_i) to it.
    # The sum of all (target - a_i) is k*target - sum = 0, so positive and negative deviations cancel.
    
    # The key insight: the minimum number of operations is k minus the size of the largest subset of elements 
    # that can be left unchanged (i.e., already equal to target) such that the remaining elements can be combined 
    # to form the needed adjustments. But this is still complex.
    
    # Known solution for this problem:
    # The answer is k - m, where m is the maximum number of elements that are already equal to target, 
    # but only if the remaining elements can be combined to form the needed adjustments. However, 
    # because we can

        

        


        




































# region fastio
BUFSIZE = 8192
class FastIO(IOBase):
    newlines = 0
    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None
 
    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()
 
    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()
 
    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)

class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
# endregion
 
if __name__ == "__main__":
    main()
