input()
if a > b:
    a,b=b,a
      
[MASK]
if n%2 == 1:
        if l <= b <= u:
            flag=True
            
else:
        if range_and((l, u), (b-d, b-c)):
            flag=True
        if range_and((l, u), (b+c, b+d)):
            flag=True
print('YES' if flag else 'NO')