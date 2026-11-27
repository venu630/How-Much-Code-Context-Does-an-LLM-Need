import re
from collections import defaultdict
import sys
 
def tableexp(n):
    res=[0]*(n+1)
    res[2]=1
    res2=[0]*(n+1)
    res2[2]=1
    res3=[0]*(n+1)
    res3[2]=0
    for i in range(3,n+1):
        js=sorted(list(range(1,i)),key = lambda j:j/i*res[j]+(i-j)/i*res[i-j])
        j=js[0]
        res[i]=1+j/i*res[j]+(i-j)/i*res[i-j]
        jj=i//2
        res2[i]=1+jj/i*res2[jj]+(i-jj)/i*res2[i-jj]
        js=sorted(list(range(1,i)),key = lambda j:j*j/i/i*res[j]+(i-j)/i*res[i-j])
        print(i,j,jj,res[i],res2[i])
    return res
 
 
    
 
def placer(lettre,n,poss, printme=True):
    if n==0:
        return [],0
    poss=poss[:]
    if len(poss)==1:
        return [poss[0]], 1 if printme else 0
    if len(poss)==2:
        a,b=poss
        s1=lettre*a+lettre+b
        s2=lettre*b+lettre+a
        if printme:
            x=wheretotest(s1)
            y=wheretotest(s2)
        else:
            x=y=0
        if x<=y:
            return [a,b], 2 if printme else 0
        else:
            return [b,a], 2 if printme else 0
    mid=len(poss)//2
    left=poss[:mid]
    right=poss[mid:]
    s1=lettre*len(left)+lettre*len(right)
    s2=lettre*len(right)+lettre*len(left)
    if printme:
        d1=wheretotest(s1)
        d2=wheretotest(s2)
    else:
        d1=d2=0
    if d1<=d2:
        p1=placer(lettre,len(left),left,printme)
        p2=placer(lettre,len(right),right,printme)
        return p1[0]+p2[0], p1[1]+p2[1]+(2 if printme else 0)
    else:
        p1=placer(lettre,len(right),right,printme)
        p2=placer(lettre,len(left),left,printme)
        return p2[0]+p1[0], p1[1]+p2[1]+(2 if printme else 0)
 
 
lettres="abcdefghijklmnopqrstuvwxyz"
lettres+=lettres.upper()
lettres+="1234567890"
 
 
def testatc(s):
    print("?", s)
    sys.stdout.flush()
    ans=int(input())
    return ans
 
def maxrepresentee(s):
    d=defaultdict(int)
    for k in s:
        d[k]+=1
    return(max(d.values()))
 
def reps(s):
    d=defaultdict(int)
    for k in s:
        d[k]+=1
    return(d.values())
 
 
nbcall=0
def wheretotest(s):
    global nbcall
    nbcall+=1
    return testatc(s)
 
nb_methodes=4
 
dd=defaultdict(int)
nb_simus=1
 
lenstr=128
 
drbest=defaultdict(int)
 
 
lestrdef=False
for k in range(nb_simus):
    
    #methode 4 : on place chaque lettre
    dp={} #determiner chaque lettre
    tr=0
    poss=list(range(lenstr))
    for i in lettres:
        nbi=lenstr-wheretotest(i*lenstr)
        if nbi and not lestrdef:
            lenstr=wheretotest(i*nbi)+nbi
            lestrdef=True
       # print("testing",i*lenstr)
        tr+=1
        #if nbi:
        #    print(i, "y est ",nbi)
        if nbi:
            dp[i]=nbi
        if sum(dp.values())==lenstr: #2.4 soumissions en moyenne de gain
            break
        if tr==len(lettres)-1: #on connait le dernier après les 61 faits. ca devrait rapporter 0.4 soumissions en moyenne.
            dp[lettres[-1]]=lenstr-sum(dp.values())
            """if lenstr-sum(dp.values()):
                print(lettres[-1], "y est ",nbi)"""
            break
    
    ss=[None]*lenstr
    poss=list(range(lenstr))
    keysleft=len(dp)
    keyss=sorted(dp.keys(), key=lambda x:-dp[x])
    for ii in range(len(keyss)):
        i=keyss[ii]
        if keysleft!=2 or dp[keyss[ii]]+dp[keyss[ii+1]]!=2:
            p=placer(i,dp[i],poss,False)
            tr+=p[1]
            for k in p[0]:
                ss[k]=i
                poss=[j for j in poss if j!=k]
            if keysleft==1:
                s="".join(ss)
        else:
            ss1=ss[:]
            ss2=ss[:]
            poss=[keyss[ii],keyss[ii+1]]
            p1,p2=[k for k in range(lenstr) if ss[k] is None]
            ss1[p1]=i
            ss2[p2]=i
            ss1[p2]=keyss[ii+1]
            ss2[p1]=keyss[ii+1]
            if wheretotest("".join(ss1)):
                tr+=1
                assert(wheretotest("".join(ss2)))==0
                s="".join(ss2)
            else:
                s="".join(ss1)
            break
        keysleft-=1
    print("!",s)
    sys.stdout.flush()
 
