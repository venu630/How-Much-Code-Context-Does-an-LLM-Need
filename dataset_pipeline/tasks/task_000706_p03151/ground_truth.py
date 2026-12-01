if sum(A)<sum(B):
  print(-1)
else:
  C = [A[i]-B[i] for i in range(N)]
  C.sort()
  D = 0
  count = 0
  for c in C:
    if c < 0:
      D += c
      count += 1
    if c >= 0:
      break
  for c in C[::-1]:
    if D<0:
      D += c
      count += 1
    if D >= 0:
      break
  print(count)