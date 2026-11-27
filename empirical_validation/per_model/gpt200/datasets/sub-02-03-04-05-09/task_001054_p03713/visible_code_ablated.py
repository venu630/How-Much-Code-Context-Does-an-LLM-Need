

import sys

import math
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache





return int(input().strip())
return input().strip()
return list(map(int,input().split()))
return list(map(str,input().split()))
return list(int(input()) for _ in range(n))
return list(input().strip() for _ in range(n))
return [list(map(int, input().split())) for _ in range(n)]
return [list(map(str, input().split())) for _ in range(n)]

print(arg); return
print("Yes"); return
print("No"); return
exit()
print(arg); exit()
print("Yes"); exit()
print("No"); exit()

return defaultdict(arg)


return pow(n, MOD-2, MOD)

    return kaijo_memo[n]
    kaijo_memo.append(1)
    kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
  return kaijo_memo[n]

    return gyaku_kaijo_memo[n]
    gyaku_kaijo_memo.append(1)
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
  return gyaku_kaijo_memo[n]

    return 1
    return 0
  ret = 1
  ret = ret * kaijo(n) % MOD
  ret = ret * gyaku_kaijo(r) % MOD
  ret = ret * gyaku_kaijo(n-r) % MOD
  return ret

  arr = []
  temp = n
      cnt=0
        cnt+=1 
        temp //= i
      arr.append([i, cnt])
    arr.append([temp, 1])
    arr.append([n, 1])
  return arr

  divisors = []
      divisors.append(i)
        divisors.append(n//i)
  return divisors

  max = int(math.sqrt(N))
  seachList = [i for i in range(2,N+1)]
  primeNum = []
    primeNum.append(seachList[0])
    tmp = seachList[0]
    seachList = [i for i in seachList if i % tmp != 0]
  primeNum.extend(seachList)
  return primeNum

        a, b = b, a % b
    return a

    return a * b // gcd (a, b)

  count = 0
    n &= n -1
    count += 1
  return count

    return base_10_to_n(X//n, n)+[X%n]
  return [X%n]

  return sum(int(str(X)[-i-1])*n**i for i in range(len(str(X))))

  count = 0
    n //= a
    count += 1
  return count



  a = i*W
    b = ((H-i)//2)*W
    c = -(-(H-i)//2)*W
    ans = min(ans,max(a,b,c)-min(a,b,c))
    b = (W//2)*(H-i)
    c = -(-W//2)*(H-i)
    ans = min(ans,max(a,b,c)-min(a,b,c))
[MASK]
print(ans)