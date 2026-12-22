

import sys
input = sys.stdin.readline

import math
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache



MOD = 10**9+7
INF = float('inf')


 input()
 input()
 input()
 input()
 input()   
 input()   
 input()   
 input()   

print("Yes");
print("No");

 

kaijo_memo = []
     
    kaijo_memo.append(1)
    kaijo_memo.append(kaijo_memo[-1]*len(kaijo_memo)%MOD)
   

gyaku_kaijo_memo = []
     
    gyaku_kaijo_memo.append(1)
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1]*pow(len(gyaku_kaijo_memo),MOD-2,MOD)%MOD)
   

     
     
  ret=1
  ret=ret*kaijo(n)%MOD
  ret=ret*gyaku_kaijo(r)%MOD
  ret=ret*gyaku_kaijo(n-r)%MOD
   

  arr= []
  temp=n
      cnt=0
        cnt+=1
        temp//=i
      arr.append([i,cnt])
    arr.append([temp,1])
    arr.append([n,1])
   

  divisors= []
      divisors.append(i)
        divisors.append(n//i)
   

      

  count=0
    n&=n-1
    count+=1
   

     
   

       

  count=0
    n//=a
    count+=1
   


N = inputI()
a = [0]+inputILs(N)

now = 1
ans = 0
flag = [0 for i in range(N+1)]
[MASK]