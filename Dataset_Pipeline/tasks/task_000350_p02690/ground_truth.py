while True:
  b += 1
  a = is_fiveroot(X+pow(b,5))
  if a[0]:
    print(a[1],b)
    exit()
  a = is_fiveroot(X-pow(b,5))
  if a[0]:
    print(a[1],-b)
    exit()