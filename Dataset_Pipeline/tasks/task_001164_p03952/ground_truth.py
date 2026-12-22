if x==1 or x==2*N+1:
  print(-1)
else:
  A = list(range(1,2*N+2))
  if x >= N+1:
    ans = A[:N]+A[x-1:]+A[N:x-1]
  else:
    ans = A[x:N+1]+A[:x]+A[N+1:]
  print("Yes")
  print(*ans,sep="\n")