    if n==len(poss):
         return poss,0
    else:
        totry="".join([lettre if i in poss[:len(poss)//2] else "#" for i in range(lenstr)])
        testres=lenstr-wheretotest(totry)
        a=placer(lettre,testres,poss[:len(poss)//2],printme=False)
        b=placer(lettre,n-testres,poss[len(poss)//2:],printme=False)
        if printme:
            print(lettre,a[0]+b[0],a[1]+b[1]+1)
        return (a[0]+b[0],a[1]+b[1]+1)
