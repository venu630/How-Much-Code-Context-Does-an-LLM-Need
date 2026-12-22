while q:
  c,d = prev
  if flag == 0:
    a = q.popleft()
  else:
    a = q.pop()
  if abs(a-c) >= abs(a-d):
    ans += abs(a-c)
    prev = (a,d)
  else:
    ans += abs(a-d)
    prev = (a,c)
  flag = 1-flag
