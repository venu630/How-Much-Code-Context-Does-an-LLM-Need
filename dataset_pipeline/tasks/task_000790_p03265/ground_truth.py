if x1==x2:
  if y1>y2:
    a = y1-y2
    print(x1+a,y2,x1+a,y1)
  else:
    a = y2-y1
    print(x1-a,y2,x1-a,y1)
    
else:
  if x1>x2:
    a = x1-x2
    print(x1,y1-a,x2,y1-a)
  else:
    a = x2-x1
    print(x2,y1+a,x1,y1+a)