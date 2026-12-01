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
    if n == 0:
        return [], 0
    if n == len(poss):
        return poss, 0
    if len(poss) == 1:
        return poss, 0
    
    mid = len(poss) // 2
    # Create test string with 'lettre' in first half of poss
    test_str = ['a'] * lenstr
    for i in range(mid):
        test_str[poss[i]] = lettre
    dist = wheretotest(''.join(test_str))
    
    # The number of 'lettre' in the first half is: mid - (lenstr - n - (lenstr - dist))
    # Actually, if we have n occurrences of 'lettre' in the whole string,
    # and we put 'lettre' in mid positions, then:
    # - If the test string has 'lettre' in exactly the positions where S has 'lettre', edit distance = lenstr - n
    # - Otherwise, edit distance > lenstr - n
    
    # Number of 'lettre' in first half = mid - (dist - (lenstr - n))
    # Because: dist = (lenstr - n) + (mid - actual_count) when we put 'lettre' in first mid positions
    # So actual_count = mid - (dist - (lenstr - n))
    
    actual_count_in_first = mid - (dist - (lenstr - n))
    
    left_pos, q1 = placer(lettre, actual_count_in_first, poss[:mid], False)
    right_pos, q2 = placer(lettre, n - actual_count_in_first, poss[mid:], False)
    
    return left_pos + right_pos, q1 + q2 + 1
 
 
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
 
