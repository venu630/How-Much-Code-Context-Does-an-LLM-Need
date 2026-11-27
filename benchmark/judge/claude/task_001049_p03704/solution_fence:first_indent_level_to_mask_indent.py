

# (10-x) ways: (0,x)-(9-x,9) -> (-x, x)
# (x) ways:    (10-x,0)-(9,x-1) -> (10-x, -10 + x)

def solve(D):

  leading_zeros = 0
  while D[-1] == 0:
    D.pop()
    leading_zeros += 1

  r = 1
  Looking at the code, I need to understand what's happening in the `solve` function.

  The function takes a deque `D` representing digits of a number, and counts solutions. After the `while D[-1] == 0` loop removes trailing zeros, we need to initialize the deque for processing.

  Looking at the algorithm:
  - It processes pairs of digits from head and tail
  - `r` starts at 1 (multiplicative accumulator)
  - The missing line should set up `D` as a deque for processing

  Wait, `D` is already passed as a deque. Looking more carefully at the function signature and usage - `D` is passed as a deque already. The `[MASK]` comes right after `r = 1`.

  Looking at the logic: after removing trailing zeros, we need to convert `D` to a deque if it isn't already, or perhaps we need to handle the case where `D` became empty or needs to be converted.

  Actually, looking at the code flow - `D` is already a deque (passed in), and after the `while D[-1] == 0` loop, we just need to proceed. But wait - `D.pop()` and `D.popleft()` are used, so it must be a deque.

  The missing line is likely `D = deque(D)` to make a copy, but `D` is already a deque...

  Looking at the structure again - after `r = 1`, the `[MASK]` line, then the `while len(D) > 2` loop. The variable `D` needs to support `popleft()` so it must be a deque.

  Since `D` is passed as a deque already, the missing line might just be converting it or perhaps it's handling the digits differently.

  Looking at the comment: `# (10-x) ways: (0,x)-(9-x,9) -> (-x, x)` - this suggests we're working with differences. The digits of D need to be converted to a signed representation perhaps.

  Actually, I think the missing line converts the digit list into a deque of the actual number's digit differences. Since `D` comes in as digits of the number D, we need to make it a deque:

  `D = deque(D)`

  But it's already a deque. Let me reconsider - maybe the missing line initializes something else, or maybe it's converting D to represent something.

  Given the while loop checks `D[-1] == 0` (which requires deque or list), and then uses `D.popleft()` later, `D` must already be a deque.

  The missing line is probably just:

  `D = deque(D)`

  to ensure it's a proper deque copy for manipulation.

  D = deque(D)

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

