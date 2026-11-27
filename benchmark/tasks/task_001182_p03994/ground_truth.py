  if i == len(L)-1:
    L[i] = (L[i] + N)%26
  elif L[i] == 0:
    continue
  elif 26-L[i]<=N:
    temp = 26-L[i]
    L[i] = 0
    N -= temp
  else:
    continue
