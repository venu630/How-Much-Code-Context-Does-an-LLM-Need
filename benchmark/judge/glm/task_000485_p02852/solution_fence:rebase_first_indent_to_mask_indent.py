# -*- coding: utf-8 -*-
import bisect
import heapq
import math
import random
import sys
from collections import Counter, defaultdict, deque
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from operator import add, mul, sub
from copy import deepcopy
sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1


def read_int():
    return int(input())


def read_int_n():
    return list(map(int, input().split()))


def read_float():
    return float(input())


def read_float_n():
    return list(map(float, input().split()))


def read_str():
    return input().strip()


def read_str_n():
    return list(map(str, input().split()))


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


@mt
def slv(N, M, S):
    def init():
        return [[INF, []] for _ in range(N+1)] 
    
    dp = init()
    dp[0] = [0, []]
    for i in range(N):
        tmp = deepcopy(dp)
        if S[i] == '1':
            continue
        for j in range(1, M+1):
            k = i + j
            if k > N:
                break
            if S[k] == '1':
                continue
            # -*- coding: utf-8 -*-
            import bisect
            import heapq
            import math
            import random
            import sys
            from collections import Counter, defaultdict, deque
            from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
            from functools import lru_cache, reduce
            from itertools import combinations, combinations_with_replacement, product, permutations
            from operator import add, mul, sub
            from copy import deepcopy
            sys.setrecursionlimit(100000)
            input = sys.stdin.readline
            INF = 2**62-1


            def read_int():
                return int(input())


            def read_int_n():
                return list(map(int, input().split()))


            def read_float():
                return float(input())


            def read_float_n():
                return list(map(float, input().split()))


            def read_str():
                return input().strip()


            def read_str_n():
                return list(map(str, input().split()))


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


            @mt
            def slv(N, M, S):
                dp = [[INF, []] for _ in range(N+1)]
                dp[0] = [0, []]

                for i in range(N):
                    if S[i] == '1':
                        continue
                    for j in range(1, M+1):
                        k = i + j
                        if k > N:
                            break
                        if S[k] == '1':
                            continue
                        if dp[i][0] + 1 < dp[k][0]:
                            dp[k][0] = dp[i][0] + 1
                            dp[k][1] = dp[i][1] + [j]
                        elif dp[i][0] + 1 == dp[k][0]:
                            if dp[i][1] + [j] < dp[k][1]:
                                dp[k][1] = dp[i][1] + [j]

                if dp[N][0] == INF:
                    return -1
                return ' '.join(map(str, dp[N][1]))


            def main():
                N, M = read_int_n()
                S = read_str()
                print(slv(N, M, S))


            if __name__ == '__main__':
                main()
        dp = tmp

    if dp[N][0] == INF:
        return -1
    return ' '.join(map(str, dp[N][1]))


def main():
    N, M = read_int_n()
    S = read_str()
    print(slv(N, M, S))


if __name__ == '__main__':
    main()
