for x,y in data:
  x,y = x-1,y-1
  if count[x] == 1:
    p[y] += p[x]
    p[x] = 0
  else:
    N = count[x]
    p[y] += 1
  count[x] -= 1
  count[y] += 1
