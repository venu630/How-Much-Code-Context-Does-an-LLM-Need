for a in A:
  if kieru and a == kieru[0]:
    kieru.popleft()
    continue
  dic[a] -= 1
  if a == (1<<(a.bit_length()-1)):
    if dic[a]:
      kieru.append(a)
      dic[a] -= 1
      ans += 1
  else:
    b = (1<<a.bit_length()) - a
    if dic[b]:
      kieru.append(b)
      dic[b] -= 1
      ans += 1
