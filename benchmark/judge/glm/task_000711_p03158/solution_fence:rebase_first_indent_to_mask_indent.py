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

    To solve this problem, we need to determine the sum of integers Takahashi collects in a game where both players alternately pick cards based on specific rules. The challenge is to efficiently compute this sum for multiple queries of different values of \( x \) chosen by Aoki.

    ### Approach
    1. **Understanding the Game Mechanics**:
       - **Takahashi's Move**: Always picks the largest remaining card.
       - **Aoki's Move**: Picks the card closest to \( x \). If there are multiple such cards, he picks the smallest one.
       - The game proceeds alternately until all cards are picked.

    2. **Key Insight**:
       - The order in which cards are picked depends on the value of \( x \). For each query \( x \), we need to simulate the game efficiently without processing each card step-by-step for every query, which would be too slow for large \( N \) and \( Q \).

    3. **Efficient Simulation**:
       - **Preprocessing**:
         - Sort the array \( A \) in ascending order (though the input is already sorted).
         - Compute prefix sums for even and odd indices (0-based or 1-based) to quickly access sums of cards picked by Takahashi in any segment.
       - **Binary Search for Aoki's Picks**:
         - For each query \( x \), use binary search to find the position where \( x \) would fit in the sorted array \( A \). This helps in determining the segment of cards Aoki might pick.
       - **Segmentation**:
         - The game can be divided into segments where Takahashi picks the largest remaining card, and Aoki picks the closest to \( x \). The sum of Takahashi's picks can be derived by considering these segments and using the precomputed prefix sums.

    ### Solution Code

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

        res = []
        for x in X:
            low = 0
            high = N
            # Find the first index where A[i] >= x
            # Using bisect_left
            left = 0
            right = N
            while left < right:
                mid = (left + right) // 2
                if A[mid] < x:
                    left = mid + 1
                else:
                    right = mid
            k = left
            # The cards are split into left part (A[0..k-1]) and right part (A[k..N-1])
            # Takahashi picks from the right part in descending order, Aoki picks from the left part in ascending order
            # The number of cards picked by Takahashi is ceil((N - k)/2) + floor(k/2)
            # Or something similar
            # The total cards picked by Takahashi is (N + 1) // 2 if the game starts with him
            # But the order depends on x
            # The right part (A[k..N-1]) is picked by Takahashi in order (largest first)
            # The left part (A[0..k-1]) is picked by Aoki in order (closest to x first)
            # The number of cards Takahashi picks from the right part is (N - k + 1) // 2
            # The number of cards Takahashi picks from the left part is k // 2
            # So total Takahashi's cards is (N - k + 1) // 2 + k // 2
            # But the sum is sum of right part's even positions (0-based) plus left part's even positions (0-based)
            # The right part is A[k..N-1], which is sorted in ascending order. Takahashi picks them in reverse order (largest first)
            # So the right part's cards are picked in order A[N-1], A[N-2], ..., A[k]
            # The number of cards picked by Takahashi from the right part is (N - k + 1 + 1) // 2 = (N - k + 2) // 2
            # Wait, no. The right part has (N - k) cards. Takahashi picks the first, third, etc., in the right part when processed in reverse.
            # So the sum is sum of A[N-1], A[N-3], ... if (N -k) is the count.
            # Similarly, the left part is A[0..k-1], sorted in ascending order. Aoki picks the closest to x first, which is A[k-1], A[k-2], etc., but Takahashi picks the remaining in the left part in even positions.
            # So the sum is sum of A[k-1], A[k-3], ... if k is the count.
            # So the total sum is sum of right part's even indices (0-based in the original array) plus left part's even indices (0-based in the original array)
            # But the right part is A[k..N-1], which in the original array is indices k to N-1. When picked in reverse, the indices are N-1, N-2, ..., k.
            # The number of cards picked by Takahashi from the right part is (N - k + 1) // 2.
            # The sum is sea[N] - sea[k] if (N -k) is even, or sea[N] - sea[k+1] + A[k] if (N -k) is odd.
            # Alternatively, the sum of the right part's even positions (0-based in the original array) is sea[N] - sea[k] if (N -k) is even, but if (N -k) is odd, it's sea[N] - sea[k+1] + A[k].
            # Similarly for the left part.
            # So the total sum is (sum of right part's even positions) + (sum of left part's even positions)
            # The right part's even positions are A[k], A[k+2], ..., A[N-1] if (N -k) is even, or A[k], A[k+2], ..., A[N-2] + A[N-1] if (N -k) is odd.
            # But Takahashi picks the largest first, so the right part's cards are picked in reverse order. So the sum is A[N-1], A[N-3], ..., which corresponds to the even indices in the original array if (N -k) is even.
            # So the sum is sea[N] - sea[k] if (N -k) is even, or sea[N] - sea[k+1] + A[k] if (N -k) is odd.
            # Similarly for the left part: the sum is sea[k] if k is even, or sea[k-1] if k is odd.
            # So the total sum is (sea[N] - sea[k] if (N -k) % 2 == 0 else sea[N] - sea[k+1] + A[k]) + (sea[k] if k % 2 == 0 else sea[k-1])
            # But wait, the left part is picked by Aoki first, so Takahashi picks the remaining cards in the left part in even positions.
            # So the sum of the left part's even positions is sea[k] if k is even, or sea[k-1] if k is odd.
            # So the total sum is (sea[N] - sea[k] if (N -k) % 2 == 0 else sea[N




def main():
    N, Q = read_int_n()
    A = read_int_n()
    X = [read_int() for _ in range(Q)]
    slv(N, Q, A, X)


if __name__ == '__main__':
    main()
