            if y1==0:
                if y2!=0:
                    X[0].append(line[i])
                else:
                    if x1>x2:
                        X[0].append([x2,y2,x1,y1])
            else:
                if y2!=C:
                    X[C].append(line[i])
                else:
                    if x1>x2:
                        X[C].append([x2,y2,x1,y1])
