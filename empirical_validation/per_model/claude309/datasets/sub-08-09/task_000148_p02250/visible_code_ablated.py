from collections import Counter
import time

def SL(S):
      
    for i in range(len(S)-2,-1,-1):
        if S[i] > S[i+1] or (S[i] == S[i+1] and t[i+1] == "L"):
              
    return t

def LMS(t):
      
    for i in range(1,len(t)):
        if t[i-1] == "L" and t[i] == "S":
              
    return lms

def Bucket(S):
      
      
    for i in sorted(bucket):
          
          
    return bucket

def STEP2(S,t,bucket,SA):
    for i in range(len(SA)):
          
        if t[tmp] == "L" and tmp > -1:
              
              
            

def STEP3(S,t,SA):
      
    for i in range(len(SA)-1,-1,-1):
          
        if t[tmp] == "S" and tmp > -1:
              
              
            
        
def InducedSorting(S):
      
      
      
      
    
            
    for i,j in enumerate(lms):
        if j:
              
              
              
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
      
      
      
      
    for i in SA:
        [MASK]
    for i in Name:
        if not i == None:
            S1.append(i)
      
      
    for i in S1:
        if i in dtmp:
              
            break
        else:
              
    
    if uniq:
          
        for i,j in enumerate(S1):
              
    else:
          
    
      
    
    for i in SA1[::-1]:
          
          
          
          
    STEP2(S,t,bucket,SA)
    STEP3(S,t,SA)
    return SA

def contain(T,sa,P):
      
      
    while(b-a > 1):
          
        if T[sa[c]:sa[c]+len(P)] < P:
              
        else:
              
    return P == T[sa[b]:sa[b]+len(P)]

T = input()
Q = int(input())
P = [input() for _ in range(Q)]
SA = InducedSorting(T+"$")
for i in P:
    if contain(T,SA,i):
        print(1)
    else:
        print(0)