while not (m>=count_turn(h_m,A-B) and m-1<count_turn(h_m1,A-B)):
  if m>=count_turn(h_m,A-B):
    ma = m
  else:
    mi = m+1
  m = (ma+mi)//2  
  h_m = [i-B*m for i in h]
  h_m1 = [i-B*(m-1) for i in h]
  h_m = h_m[bisect(h_m,0):]
  h_m1 = h_m1[bisect(h_m1,0):]
