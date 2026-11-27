

import sys

import math
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache





 input()
 input()
 input()
 input()
 input()    
 input()    
  input()    
  input()    

print(arg); 
print("Yes"); 
print("No"); 
exit()
print(arg); exit()
print("Yes"); exit()
print("No"); exit()

 


   

     
    kaijo_memo.append(1)
  while(len(kaijo_memo) <= n):
    kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
   

     
    gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n):
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
   

     
     
  ret = 1
  ret = ret * kaijo(n) % MOD
  ret = ret * gyaku_kaijo(r) % MOD
  ret = ret * gyaku_kaijo(n-r) % MOD
   

  arr = []
  temp = n
  for i in range(2, int(-(-n**0.5//1))+1):
      cnt=0
      while temp%i==0: 
        cnt+=1 
        temp //= i
      arr.append([i, cnt])
    arr.append([temp, 1])
    arr.append([n, 1])
   

  divisors = []
  for i in range(1, int(n**0.5)+1):
      divisors.append(i)
        divisors.append(n//i)
   

  max = int(math.sqrt(N))
  seachList = [i for i in range(2,N+1)]
  primeNum = []
  while seachList[0] <= max:
    primeNum.append(seachList[0])
    tmp = seachList[0]
    seachList = [i for i in seachList if i % tmp != 0]
  primeNum.extend(seachList)
   

    while b:
        a, b = b, a % b
     

           

  count = 0
  while n:
    n &= n -1
    count += 1
   

      
   

       

  count = 0
  while n>=a:
    n //= a
    count += 1
   



for i in range(1,H):
  a = i*W
    b = ((H-i)//2)*W
    c = -(-(H-i)//2)*W
    ans = min(ans,max(a,b,c)-min(a,b,c))
    b = (W//2)*(H-i)
    c = -(-W//2)*(H-i)
    ans = min(ans,max(a,b,c)-min(a,b,c))
[MASK]
print(ans)