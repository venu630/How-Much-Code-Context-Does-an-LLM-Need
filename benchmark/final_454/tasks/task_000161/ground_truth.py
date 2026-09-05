    while i<=500000:
        if i%10==0:
            dis=-(dis//(-1.3))
        if right:
            x+=dis
            if x>n:
                x=n
            temp=fl(a,b,x)
        else:
            x-=dis
            if x<0:
                x=0
            temp=fl(a,b,x)
        if temp>=pretemp:
            pass
        elif temp<pretemp:
            right=(right-1)*(-1)
        pretemp=temp
        i+=1
