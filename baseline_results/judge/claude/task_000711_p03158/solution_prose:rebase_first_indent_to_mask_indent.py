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

    import bisect

    ans_list = []
    for x in X:
        # Find Aoki's pick: closest to x in A[0..N-2]
        idx = bisect.bisect_left(A, x, 0, N-1)
        # candidates: idx-1 and idx (within 0..N-2)
        if idx == 0:
            p = 0
        elif idx >= N-1:
            p = N-2
        else:
            if x - A[idx-1] <= A[idx] - x:
                p = idx-1
            else:
                p = idx

        # Remaining after removing A[N-1] and A[p]: 
        # left part: A[0..p-1], right part: A[p+1..N-2]
        # Combined length: N-2, Takahashi takes from top: positions N-3, N-5,... (0-indexed)
        # Sum of even-indexed from end in combined array
        # Use prefix sums: sea (even positions 0,2,4..) and soa (odd positions)
        # Combined array positions: 0..p-1 then p+1..N-2
        # Length = N-2, Takahashi takes indices N-3, N-5,... from combined

        total = A[N-1]
        combined_len = N - 2
        # Takahashi takes floor(combined_len/2) cards at positions combined_len-1, combined_len-3,...
        # These are positions with (combined_len-1-i) even, i.e., same parity as combined_len-1
        parity = (combined_len - 1) % 2  # parity of positions Takahashi takes
        # In left part A[0..p-1]: indices 0..p-1, take those with index%2==parity
        # In right part A[p+1..N-2]: indices in combined are p..N-3, take those with index%2==parity
        for i in range(combined_len - 1, -1, -2):
            orig = i if i < p else i + 1
            total += A[orig]
        ans_list.append(total)

    print('\n'.join(map(str, ans_list)))




def main():
    N, Q = read_int_n()
    A = read_int_n()
    X = [read_int() for _ in range(Q)]
    slv(N, Q, A, X)


if __name__ == '__main__':
    main()
