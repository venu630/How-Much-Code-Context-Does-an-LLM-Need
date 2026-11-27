  for i in range(0,62):
    zero , one = 0 , 0
    for j in range(len(ar)):
      if ar[j]%2 == 1:
        one+=1
      else:
        zero+=1
      ar[j]//=2
    
    idsum =  ((one%mod * zero%mod)%mod * (1 << i)%mod)%mod
    ans = (ans%mod + idsum%mod)%mod
