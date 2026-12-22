sys.setrecursionlimit(20000)


[MASK]
def lcm(x, y):
     
def doit(a):
    
    
  """
  aa = dict()
  for x in a:
    print("xa", x, file=sys.stderr)
    if not x[0] in aa:
      aa[x[0]] = 0
    aa[x[0]] += 1
    if not x[1] in aa:
      aa[x[1]] = 0
    aa[x[1]] += 1
  print(aa, file=sys.stderr)
  """
  odds=0
  oddkeys= []
  for k, v in a.items():
      odds+=1
        
        
      oddkeys.append(k)
    start=oddkeys[0]
    start=list(a.keys())[0]
  while len(a) > 0:
    xxx=a[start].pop(0)
      del a[start]
    a[xxx].remove(start)
      del a[xxx]
    
    yyy=a[xxx].pop(0)
      del a[xxx]
    a[yyy].remove(xxx)
      del a[yyy]
    
      start=yyy
      start=list(a.keys())[0]
      
      
def yn():
    
    
doit(a)
