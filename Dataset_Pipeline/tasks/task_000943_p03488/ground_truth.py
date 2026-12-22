while(True):
    if(len(s)==now):
        break
    if(s[now]=='T'):
        
        if(chain>0):
            seg[xy].append(chain)
            chain=0
        xy = 1-xy
    else:
        chain+=1
    now+=1
