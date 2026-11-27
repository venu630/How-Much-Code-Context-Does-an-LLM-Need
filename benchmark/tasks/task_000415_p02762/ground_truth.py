while Q:
  n += 1
  q = deque([Q.pop()])
  cluster[q[0]] = n
  c = 1
  while q:
    i = q.popleft()
    for j in friend[i]:
      if cluster[j] == None:
        cluster[j] = n
        c += 1
        Q.remove(j)
        q.append(j)
  count.append(c)
