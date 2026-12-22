from collections import Counter
import time

    t = ["S"]*len(S)
            t[i] = "L"
     

    lms = [False]*len(t)
            lms[i] = True
     

    bucket = Counter(S)
    tmp = 0
        bucket[i] = {"chead":tmp,"ctail":tmp+bucket[i]-1}
        tmp = bucket[i]["ctail"]+1
     

        tmp = SA[i]-1
            head = bucket[S[tmp]]["chead"]
            SA[head] = tmp
            bucket[S[tmp]]["chead"]+=1

    bucket = Bucket(S)
        tmp = SA[i]-1
            tail = bucket[S[tmp]]["ctail"]
            SA[tail] = tmp
            bucket[S[tmp]]["ctail"]-=1
        
    l = len(S)
    t = SL(S)
    lms = LMS(t)
    bucket = Bucket(S)
    SA=[-1]*l
    P1 = [i for i in range(l) if lms[i]]
            tail = bucket[S[i]]["ctail"]
            SA[tail] = i
            bucket[S[i]]["ctail"] -= 1
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
    prev = None
    Name = [None]*l
    name = 0
    S1 = []
        [MASK]
            S1.append(i)
    uniq = True
    dtmp = {}
            uniq = False
            
            dtmp[i] = True
    
        SA1 = [None]*len(S1)
            SA1[j] = i
        SA1 = InducedSorting(S1)
    
    bucket = Bucket(S)
    SA=[-1]*l
        p = P1[i]
        tail = bucket[S[p]]["ctail"]
        SA[tail] = p
        bucket[S[p]]["ctail"] -= 1
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
     

    a = 0
    b = len(T)
        c = (a+b)//2
            a = c
            b = c
       

  input()
  input()
  input()    
        print(1)
        print(0)