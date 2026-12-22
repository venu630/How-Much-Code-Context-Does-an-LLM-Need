while True:
  ans += 1
  now = a[now]
  if flag[now] == 1:
    print(-1)
    exit()
  flag[now] = 1
  if now == 2:
    print(ans)
    exit()
