# -*- coding: utf-8 -*-
 

#############
# Libraries #
#############
 

# ... 


#############
# Constants #
#############
 

# ... 






















def int_log(n, a):
  count = 0
  while n>=a:
    n //= a
    count += 1
  return count

#############
# Main Code #
#############

N = inputI()
a = [0]+inputILs(N)

now = 1
ans = 0
flag = [0 for i in range(N+1)]
[MASK]