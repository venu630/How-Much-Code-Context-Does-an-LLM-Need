    for i in S:
        if i=="A":
            t=1
            continue
        if i=="B" and t==1:
            t=2
            continue
        if i=="C" and t==2:
            t=0
            ans+=1
            continue
        t=0
