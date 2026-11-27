for i in range(N+1):
  y,x = wall[i]//W, wall[i]%W
  left = INF
  for j in range(i+1,N+1):
    ny,nx = wall[j]//W, wall[j]%W
    if nx<x or ny<y: continue
    if nx<left:
      graph[i].append(j)
      graph2[j].append(i)
      left = nx
