if N%2:
  c = S[N//2]
  l,r = N//2-1,N//2+1
  ans = N//2+1
  while l>=0 and c == S[l] == S[r]:
    ans += 1
    l -= 1
    r += 1
  print(ans)
else:
  ans = N//2
  l,r = N//2-1,N//2
  while l>=0 and S[l] == S[r] == S[l+1]:
    ans += 1
    l -= 1
    r += 1
  print(ans)