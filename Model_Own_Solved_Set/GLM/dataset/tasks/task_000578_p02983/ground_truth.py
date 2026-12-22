if n<2*p:
  mini = 9999999999
  for i in range(l,r):
    for j in range(i+1,r+1):
      tmp = (i*j)%p
      if tmp<mini:
        mini=tmp
else:
  lis = list(range(l,r+1))[:p+1]
  lis = list(set([li%p for li in lis]))
  mini = 9999999999
  for i in lis:
    for j in lis:
      tmp = (i*j)%p
      if tmp<mini:
        mini=tmp
