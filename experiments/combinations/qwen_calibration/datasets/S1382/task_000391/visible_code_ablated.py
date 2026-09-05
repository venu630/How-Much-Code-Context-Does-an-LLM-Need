from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


 


 


 


 


    


    


    


 


 


    if show_flg:
        


    for i in range(len(mat)):
        






    N,P=MI()
    A=LI()
    total=sum(A)
    dp= [0]* (total+1)
    dp[0]=1



    [MASK]

    ans=0
    for i in range(total+1):
        if i % 2 == P:
            ans+=dp[i]
    


if __name__ == '__main__':
    main()