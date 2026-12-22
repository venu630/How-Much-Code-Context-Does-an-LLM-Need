for x in range(m):
#  a.append(int(input()))
  t, u = [int(x) for x in input().split()]
  #print(t, u, file=sys.stderr)
  if not t in a:
    a[t] = []
  a[t].append(u)
  if not u in a:
    a[u] = []
  a[u].append(t)
