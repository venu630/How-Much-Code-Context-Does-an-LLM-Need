for i in range(m):
    if l[i][0]-1 not in dic1:
       dic1[l[i][0]-1] = 1
    else:
        dic1[l[i][0]-1] += 1
    if l[i][1]-1 not in dic2:
       dic2[l[i][1]-1] = 1
    else:
        dic2[l[i][1]-1] += 1 
    edge.append([l[i][0], l[i][1]])
    graph1[l[i][0] - 1][l[i][1] - 1] = l[i][2]
    graph2[l[i][0] - 1][l[i][1] - 1] = -l[i][2]
