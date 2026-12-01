if A <= B:
  if N != 1:
    print((A+B*(N-1))-(B+A*(N-1))+1)
  else:
    if A==B:
      print(1)
    else:
      print(0)
else:
  print(0)
