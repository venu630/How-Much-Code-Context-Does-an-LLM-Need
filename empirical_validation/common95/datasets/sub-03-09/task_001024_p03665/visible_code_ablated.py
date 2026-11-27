from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


return int(input())


return map(int, input().split())


return input()


return map(str, input().split())


return [int(i) for i in input().split()]


return [int(i)-1 for i in input().split()]


return [ord(i)-97 for i in input()]


return chr(nn+97)


return sys.stdin.readline().rstrip()


    if show_flg:
        print(*inp, end=end)


    for i in range(len(mat)):
        print(*mat[i])


YNL = {False: 'No', True: 'Yes'}
YNU = {False: 'NO', True: 'YES'}
MOD = 10**9+7
inf = float('inf')
IINF = 10**10
l_alp = string.ascii_lowercase
u_alp = string.ascii_uppercase
ts = time.time()
nums = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']


show_flg = False


    N, P = MI()
    A = LI()
    total = sum(A)
    dp = [0] * (total+1)
    dp[0] = 1



    [MASK]

    ans = 0
    for i in range(total+1):
        if i % 2 == P:
            ans += dp[i]
    print(ans)


if __name__ == '__main__':
    main()