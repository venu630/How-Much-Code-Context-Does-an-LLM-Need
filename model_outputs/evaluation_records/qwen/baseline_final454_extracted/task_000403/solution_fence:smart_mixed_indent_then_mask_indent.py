

# (10-x) ways: (0,x)-(9-x,9) -> (-x, x)
# (x) ways:    (10-x,0)-(9,x-1) -> (10-x, -10 + x)

def solve(D):

  leading_zeros = 0
  while D[-1] == 0:
    D.pop()
    leading_zeros += 1

  r = 1
    while len(D) > 2:
      h,t = D.popleft(), D.pop()
      c = h + t

      if -1 <= c <= 0:
        r *= 10-t
        D[0] += c*10
      elif 9 <= c <= 10:
        r *= t
        c -= 10
        D[0] += c*10
        D[-1] += 1
        i = len(D)-1
        while i > 0 and D[i] == 10:
          D[i] = 0
          D[i-1] += 1
          i -= 1
      else:
        r = 0
        D.clear()

    if len(D) == 2:
      h,t = D.popleft(), D.pop()
      c = h + t
      if c == 0:
        r *= 10 - t
      elif c == 9:
        r *= t
      else:
        r = 0

    if len(D) == 1:
      r *= 10 if D[0] == 0 else 0

    if r != 0 and leading_zeros > 0:
      r *= 9
      r *= 10**(leading_zeros-1)

    return r


  from collections import deque
  from random import randint


  D = deque(map(int,input()))
  r = solve(deque(D))

  Q = deque(D)
  for d in D:
    Q.appendleft(0)
    temp = solve(deque(Q))
    r += temp

  if r == 0:
    Q = deque(D)
    for d in D:
      Q.append(0)
      r = solve(deque(Q))
      if r != 0:
        break

  print(r)


  # N = 10000
  # for s in range(N):


  #   t1 = list(map(int,str(randint(1,10**9))))
  #   t2 = t1[::-1]
  #   d1 = sum(t1[i]*10**i for i in range(len(t1)))
  #   d2 = sum(t2[i]*10**i for i in range(len(t2)))
  #   d = abs(d1-d2)
  #   if d == 0:
  #     continue

  #   #print(d)
  #   D = deque(map(int,str(d)))

  #   r = solve(D.copy())

  #   Q = D.copy()
  #   for d in D:
  #     Q.appendleft(0)
  #     r += solve(Q.copy())

  #   if r == 0:
  #     print('fail')

  while len(D) > 2:
    h,t = D.popleft(), D.pop()
    c = h + t

    if -1 <= c <= 0:
      r *= 10-t
      D[0] += c*10
    elif 9 <= c <= 10:
      r *= t
      c -= 10
      D[0] += c*10
      D[-1] += 1
      i = len(D)-1
      while i > 0 and D[i] == 10:
        D[i] = 0
        D[i-1] += 1
        i -= 1
    else:
      r = 0
      D.clear()

  if len(D) == 2:
    h,t = D.popleft(), D.pop()
    c = h + t
    if c == 0:
      r *= 10 - t
    elif c == 9:
      r *= t
    else:
      r = 0

  if len(D) == 1:
    r *= 10 if D[0] == 0 else 0

  if r != 0 and leading_zeros > 0:
    r *= 9
    r *= 10**(leading_zeros-1)

  return r


from collections import deque
from random import randint


D = deque(map(int,input()))
r = solve(deque(D))

Q = deque(D)
for d in D:
  Q.appendleft(0)
  temp = solve(deque(Q))
  r += temp

if r == 0:
  Q = deque(D)
  for d in D:
    Q.append(0)
    r = solve(deque(Q))
    if r != 0:
      break

print(r)


# N = 10000
# for s in range(N):


#   t1 = list(map(int,str(randint(1,10**9))))
#   t2 = t1[::-1]
#   d1 = sum(t1[i]*10**i for i in range(len(t1)))
#   d2 = sum(t2[i]*10**i for i in range(len(t2)))
#   d = abs(d1-d2)
#   if d == 0:
#     continue

#   #print(d)
#   D = deque(map(int,str(d)))

#   r = solve(D.copy())

#   Q = D.copy()
#   for d in D:
#     Q.appendleft(0)
#     r += solve(Q.copy())

#   if r == 0:
#     print('fail')

