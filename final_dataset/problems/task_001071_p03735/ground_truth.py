    for i in range(N):
        x,y=r[i],b[i]
        if X>r[i]:
            init_val[i]=r[i]
        elif X>b[i]:
            q_append((r[i],i,i))
            q_append((r[i],-1,i))
        else:
            q_append((b[i],i,i))
            q_append((r[i],i,i))
            q_append((r[i],-1,i))
