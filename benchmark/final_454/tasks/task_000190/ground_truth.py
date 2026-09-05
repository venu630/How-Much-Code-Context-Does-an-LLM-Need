while todo:
  v,ary=todo.pop()
  path[v]=ary
  mi[v]=0
  for i,nv in ki[v]:
    if mi[nv]==1:
      ary.add(i)
      todo.append([nv,ary.copy()])
      ary.discard(i)
      mi[nv]=1
