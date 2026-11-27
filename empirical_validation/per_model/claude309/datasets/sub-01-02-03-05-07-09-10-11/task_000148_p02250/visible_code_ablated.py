    t= ["S"]*len(S)
        if S[i] > S[i+1] or (S[i] == S[i+1] and t[i+1] == "L"):
            t[i]="L"
     
    lms= [False]*len(t)
        if t[i-1] == "L" and t[i] == "S":
            lms[i]=True
     
    bucket=Counter(S)
    tmp=0
        bucket[i]= {"chead":tmp,"ctail":tmp+bucket[i]-1}
        tmp=bucket[i]["ctail"]+1
     
        tmp=SA[i]-1
        if t[tmp] == "L" and tmp > -1:
            head=bucket[S[tmp]]["chead"]
            SA[head]=tmp
            bucket[S[tmp]]["chead"]+=1
    bucket=Bucket(S)
        tmp=SA[i]-1
        if t[tmp] == "S" and tmp > -1:
            tail=bucket[S[tmp]]["ctail"]
            SA[tail]=tmp
            bucket[S[tmp]]["ctail"]-=1
    l=len(S)
    t=SL(S)
    lms=LMS(t)
    bucket=Bucket(S)
    SA=[-1]*l
    P1= [i for i in range(l)if lms[i]]
        if j:
            tail=bucket[S[i]]["ctail"]
            SA[tail]=i
            bucket[S[i]]["ctail"]-=1
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
    prev=None
    Name= [None]*l
    name=0
    S1= []
        [MASK]
        if not i == None:
            S1.append(i)
    uniq=True
    dtmp= {}
        if i in dtmp:
            uniq=False
            
        else:
            dtmp[i]=True
    if uniq:
        SA1= [None]*len(S1)
            SA1[j]=i
    else:
        SA1=InducedSorting(S1)
    bucket=Bucket(S)
    SA=[-1]*l
        p=P1[i]
        tail=bucket[S[p]]["ctail"]
        SA[tail]=p
        bucket[S[p]]["ctail"]-=1
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
     
    a=0
    b=len(T)
        c= (a+b)//2
        if T[sa[c]:sa[c]+len(P)] < P:
            a=c
        else:
            b=c
     
input()
input()
 input()   
    if contain(T,SA,i):
        print(1)
    else:
        print(0)