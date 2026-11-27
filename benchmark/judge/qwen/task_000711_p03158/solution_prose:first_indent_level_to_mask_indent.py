# -*- coding: utf-8 -*-

import sys
# sys.setrecursionlimit(10**6)
# buff_readline = sys.stdin.buffer.readline
buff_readline = sys.stdin.readline
readline = sys.stdin.readline

INF = 2**62-1


def read_int():
    return int(buff_readline())


def read_int_n():
    return list(map(int, buff_readline().split()))


def read_float():
    return float(buff_readline())


def read_float_n():
    return list(map(float, buff_readline().split()))


def read_str():
    return readline().strip()


def read_str_n():
    return readline().strip().split()


def error_print(*args):
    print(*args, file=sys.stderr)


def mt(f):
    import time

    def wrap(*args, **kwargs):
        s = time.time()
        ret = f(*args, **kwargs)
        e = time.time()

        error_print(e - s, 'sec')
        return ret

    return wrap


class Bisect:
    def __init__(self, func):
        self.__func = func

    def bisect_left(self, x, lo, hi):
        while lo < hi:
            mid = (lo+hi)//2
            if self.__func(mid) < x:
                lo = mid+1
            else:
                hi = mid
        return lo

    def bisect_right(self, x, lo, hi):
        while lo < hi:
            mid = (lo+hi)//2
            if x < self.__func(mid):
                hi = mid
            else:
                lo = mid+1
        return lo


# @mt
def slv(N, Q, A, X):

    from itertools import accumulate
    sa = [0] + list(accumulate(A))
    sea = [0] + list(accumulate(a if i % 2 == 0 else 0 for i, a in enumerate(A)))
    soa = [0] + list(accumulate(a if i % 2 == 1 else 0 for i, a in enumerate(A)))

    # Precompute the total sum Takahashi gets for each possible number of cards taken by Takahashi
    # Since Takahashi always takes the largest remaining card, the order of cards taken is fixed:
    # Takahashi takes A[N-1], A[N-3], A[N-5], ... (0-indexed, from the end)
    # Aoki takes A[N-2], A[N-4], A[N-6], ...
    
    # For a given x, simulate the game:
    # - Takahashi always takes the largest remaining card
    # - Aoki takes the card closest to x (smallest if tie)
    
    # However, simulating each query naively would be O(N*Q) which is too slow (N, Q up to 10^5)
    
    # Key insight: The game outcome depends only on how many cards Aoki takes before Takahashi's turn
    # But actually, the order of removal depends on x, so we need a smarter approach.
    
    # Alternate approach:
    # Since Takahashi always takes the largest remaining card, the cards are removed in a specific pattern.
    # Let's think about the positions in the sorted array A (ascending).
    # After sorting (already sorted ascending), the largest is at the end.
    # Takahashi takes from the right end, Aoki takes based on proximity to x.
    
    # We can precompute for each possible "state" (which cards remain) but that's too expensive.
    
    # Better approach: 
    # Notice that the game is deterministic: 
    # - Takahashi always takes the maximum remaining
    # - Aoki takes the element closest to x (with tie-breaking to smallest)
    
    # We can simulate the game using two pointers and binary search for Aoki's choice.
    # But doing this for each query would be O(N*Q) = 10^10 worst-case.
    
    # We need to optimize further.
    
    # Observation: The sequence of moves is fixed in terms of which positions are taken by Takahashi and Aoki,
    # but the actual cards taken by Aoki depend on x. However, the *set* of cards Takahashi takes is always
    # the same: the cards at odd positions from the end (0-indexed from the end: positions N-1, N-3, N-5, ...).
    # Wait, is that true? Let's check the sample:
    # A = [3,5,7,11,13], N=5
    # Takahashi takes: 13 (largest), then 11 (largest remaining), then 3 (only one left)
    # Positions in A (0-indexed): 4, 3, 0 -> not a fixed pattern.
    
    # So the set of cards Takahashi takes *does* depend on Aoki's choices, which depend on x.
    
    # Let's reexamine the sample:
    # x=9: 
    #   Takahashi: 13 (largest)
    #   Aoki: closest to 9 is 7 or 11? |9-7|=2, |9-11|=2 -> take smallest, so 7
    #   Takahashi: 11 (largest remaining)
    #   Aoki: closest to 9 among [3,5] is 5 (|9-5|=4, |9-3|=6)
    #   Takahashi: 3
    # So Takahashi gets 13+11+3=27
    
    # x=10:
    #   Takahashi: 13
    #   Aoki: closest to 10: |10-7|=3, |10-11|=1 -> take 11? But wait, 11 is still there? 
    #   Actually after Takahashi takes 13, remaining: [3,5,7,11]
    #   |10-7|=3, |10-11|=1 -> 11 is closer, so Aoki takes 11
    #   Takahashi: 7 (largest remaining)
    #   Aoki: closest to 10 among [3,5] is 5
    #   Takahashi: 3
    # So Takahashi gets 13+7+3=23
    
    # So the key is: Takahashi doesn't always get the same cards.
    
    # We need an efficient way to compute for each x.
    
    # Alternate idea: 
    # Since Takahashi always takes the maximum, the game can be viewed as:
    # - Cards are removed from the right (by Takahashi) and from arbitrary positions (by Aoki).
    # - The order of removal matters for which cards are available when.
    
    # We can use a segment tree or Fenwick tree to simulate removals, but Q and N are 10^5, so O(Q log^2 N) might work.
    
    # However, the problem is asking for a solution that passes in time, and the sample code structure suggests
    # there's a mathematical insight or preprocessing.
    
    # Let's look at the provided code structure:
    # It precomputes prefix sums for the array A, and also two arrays:
    #   sea: sum of elements at even indices (0-indexed) in A
    #   soa: sum of elements at odd indices (0-indexed) in A
    # But note: the sample doesn't use these directly.
    
    # Wait, in the sample:
    # A = [3,5,7,11,13] (0-indexed: 0:3, 1:5, 2:7, 3:11, 4:13)
    # sea = [0, 3, 3, 10, 10, 23]  # cumulative sum of A[i] for i even (0,2,4)
    # soa = [0, 0, 5, 5, 16, 16]   # cumulative sum of A[i] for i odd (1,3)
    
    # But in the game, Takahashi doesn't necessarily get the even-indexed elements.
    
    # Another observation: 
    # Since Takahashi always takes the largest remaining, the game is equivalent to:
    # - The cards are in a sorted list.
    # - Takahashi always takes from the right end.
    # - Aoki takes the card closest to x, which could be from anywhere.
    
    # We can think of the game as: 
    #   Let L=0, R=N-1 (pointers to the current remaining segment)
    #   But Aoki might take from the middle, so we need a data structure that supports:
    #     - Find the element closest to x in the current set
    #     - Remove an element
    #     - Find the maximum element (which is just the rightmost in sorted order, but if we remove from the middle, the "rightmost" is still the max)
    
    # Since the array is sorted, the maximum is always A[R] if we maintain that the remaining cards are a subset of A[L:R+1] but that's not true if Aoki removes from the middle.
    
    # Actually, the remaining cards are not necessarily contiguous in the original array after Aoki removes from the middle.
    
    # We need a different approach.
    
    # Insight: 
    # The game is deterministic, and the sequence of moves is fixed in terms of the relative order of the cards.
    # For a given x, we can determine the order of removals by:
    #   - Maintaining a sorted list of remaining cards (we can use a balanced BST, but in Python we can use sorted list from sortedcontainers, but that's not standard)
    #   - Or use a Fenwick tree / segment tree to simulate removals and find the closest to x.
    
    # Given constraints (N, Q up to 10^5), an O(Q log^2 N) solution might be acceptable.
    
    # However, the problem is from AtCoder and the sample code structure suggests a simpler solution.
    
    # Let me reexamine the sample outputs:
    # x=1 -> 31
    # x=4 -> 31
    # x=9 -> 27
    # x=10 -> 23
    # x=13 -> 23
    
    # Total sum of A = 3+5+7+11+13 = 39
    # Takahashi's sum + Aoki's sum = 39
    # For x=1: Takahashi=31, Aoki=8
    # For x=4: Takahashi=31, Aoki=8
    # For x=9: Takahashi=27, Aoki=12
    # For x=10: Takahashi=23, Aoki=16
    # For x=13: Takahashi=23, Aoki=16
    
    # Notice that for x=1 and x=4, Takahashi gets the same sum; for x=10 and x=13, same sum.
    
    # What




def main():
    N, Q = read_int_n()
    A = read_int_n()
    X = [read_int() for _ in range(Q)]
    slv(N, Q, A, X)


if __name__ == '__main__':
    main()
