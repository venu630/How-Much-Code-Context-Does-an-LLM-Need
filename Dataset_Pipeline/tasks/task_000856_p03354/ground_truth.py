for r in U.roots():
  MEMBER = U.members(r)
  NUMBER = [L[i] for i in MEMBER]
  NUMBER.sort()
  while MEMBER and NUMBER:
    if MEMBER[-1] == NUMBER[-1]:
      count += 1
      MEMBER.pop()
      NUMBER.pop()
    elif MEMBER[-1]>NUMBER[-1]:
      MEMBER.pop()
    else:
      NUMBER.pop()
