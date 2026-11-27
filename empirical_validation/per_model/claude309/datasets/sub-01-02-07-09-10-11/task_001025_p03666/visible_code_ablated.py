input()
if a > b:
    a,b=b,a
def range_and(a, b):
      
[MASK]
if n%2 == 1:
    for u,l in cand:
        if l <= b <= u:
            flag=True
            
else:
    for l,u in cand:
        if range_and((l, u), (b-d, b-c)):
            flag=True
        if range_and((l, u), (b+c, b+d)):
            flag=True
print('YES' if flag else 'NO')