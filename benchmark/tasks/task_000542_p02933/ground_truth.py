  for x in s:
    if now == None:
      now = x
    else:
      now += x
    if prev == now:
      now += x
    else:
      res += 1
      prev = now
      now = None
    print(prev, now, res, file=sys.stderr)
