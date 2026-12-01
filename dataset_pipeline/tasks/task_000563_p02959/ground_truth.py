  if A[i] >= B[i]:
    ans += B[i]
  else:
    ans += A[i]
    if A[i+1]>B[i]-A[i]:
      ans += B[i]-A[i]
      A[i+1] -= B[i]-A[i]
    else:
      ans += A[i+1]
      A[i+1] = 0
