for i in range(1,W):
  a = i*H
  if W-i>=2:
    b = ((W-i)//2)*H
    c = -(-(W-i)//2)*H
    ans = min(ans,max(a,b,c)-min(a,b,c))
  if H >= 2:
    b = (H//2)*(W-i)
    c = -(-H//2)*(W-i)
    ans = min(ans,max(a,b,c)-min(a,b,c))
