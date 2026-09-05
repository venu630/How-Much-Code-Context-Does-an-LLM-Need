    for i in YI:
        x0,y0 = points[i]
        if x0 >= offset:
            continue

        t = y0
        for j in XI[x0+1:offset]:
            x,y = points[j]
            if y >= y0:
                ds.union(i,j)
                t = max2(t, y)
        offset = x0

        if y_max_connected >= y0:
            ds.union(rep, i)
            y_max_connected = max2(y_max_connected,t)
        else:
            y_max_connected = t
            rep = i
