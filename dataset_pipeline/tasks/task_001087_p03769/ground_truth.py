    if(now[1]==-1):
        used += 1
        for j in range(now[2]):
            ans.append(used)
    else:
        used+=2
        for j in range(now[1]):
            ans.append(used-1)
        for j in range(now[2]):
            ans.append(used)
        for j in range(now[1]):
            ans.append(used-1)
        for j in range(now[2]):
            ans.append(used)
