  if mi + 1 == ma:
    if l[mi]+l[ma]==s:
      return 1
    if l[mi] == s or  l[ma] == s:
      if l[mi] == s and  l[ma] == s:
        return 2
      else:
        return 1
    else:
      return 0
  else:
    return f(mi+1,ma-1,s) + f(mi+1,ma-1,s-l[mi]) + f(mi+1,ma-1,s-l[ma]) + f(mi+1,ma-1,s-l[mi]-l[ma]) % MOD
