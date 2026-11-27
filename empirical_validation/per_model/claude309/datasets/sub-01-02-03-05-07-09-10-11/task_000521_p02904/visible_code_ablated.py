input()
input()



    SEG[i+seg_el]=A[i]

    SEG[i]=min(SEG[i*2],SEG[i*2+1])

    i=n+seg_el
    SEG[i]=x
    i>>=1
        SEG[i]=min(SEG[i*2],SEG[i*2+1])
        i>>=1

    L=l+seg_el
    R=r+seg_el
    ANS=1<<30
    [MASK]
     


    SEG2[i+seg_el]=A[i]

    SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])

    i=n+seg_el
    SEG2[i]=x
    i>>=1
        SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])
        i>>=1

    L=l+seg_el
    R=r+seg_el
    ANS=-1
        if L & 1:
            ANS=max(ANS,SEG2[L])
            L+=1
        if R & 1:
            R-=1
            ANS=max(ANS,SEG2[R])
        L>>=1
        R>>=1
     


    if Group[x]==-1:
        
        x=Group[x]
     

    if find(x) != find(y):
        Group[find(y)]=Group[find(x)]=min(find(y),find(x))
    if A[i]>A[i-1]:
        count+=1
    else:
        count=0
    if count>=K-1:
        Group[i-K+1]=-1
    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,i+1)
print(len(set(B)))