# ... 












def divisor(n): #nの約数を全て求める
  i = 1
  table = []
  while i * i <= n:
    if n%i == 0:
      table.append(i)
      table.append(n//i)
    i += 1
  table = list(set(table))
  return table

# ... 


 
def is_prime(n):
  for i in range(2, n + 1):
    if i * i > n:
      break
    if n % i == 0:
      return False
  return n != 1
 
#input stock
"""

# ... 

#list
a = list(map(int, input().split()))
a,b = map(int, input().split())
 
d=[]

# ... 


#math
"""
#切り捨て
math.floor()
# 切り上げ
math.ceil()
"""
 
#######################################

# ... 

l,r = map(int, input().split())
n = r-l+1
 
[MASK]

 
print(mini)