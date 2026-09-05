    if (k>>i)&1:
      if A[i] in temp:
        data.append(0)
        flag = 1
        break
      temp.add(A[i])
    else:
      if 24-A[i] in temp:
        data.append(0)
        flag = 1
        break
      temp.add(24-A[i])
