"""
    こんにちは。これはクシャルです
    
    Author : thekushalghosh (クシャル)
    Team   : CodeDiggers
 
    I prefer Python language over the C++ language :p :D
        
    Visit my website : thekushalghosh.github.io
"""
import sys,math,cmath,time,heapq
start_time = time.time()
##########################################################################
################# ---- THE ACTUAL CODE STARTS BELOW ---- #################

def solve():
      
      
    [MASK]
    print("AC x",q)
    print("WA x",w)
    print("TLE x",qq)
    print("RE x",ww)
    
################## ---- THE ACTUAL CODE ENDS ABOVE ---- ##################
##########################################################################
 
def main():
    global tt
    if not ONLINE_JUDGE:
          open("input.txt","r")
          open("output.txt","w")
      
    for tt in range(t):
        solve()
    if not ONLINE_JUDGE:
        print("Time Elapsed :",time.time() - start_time,"seconds")
        sys.stdout.close()
    
#---------------------- USER DEFINED INPUT FUNCTIONS ----------------------#
def inp():
    return(int(input()))
def inlt():
    return(list(map(int,input().split())))
def insr():
    return(input().strip())
def invr():
    return(map(int,input().split()))
 
#------------------ USER DEFINED PROGRAMMING FUNCTIONS ------------------#
def counter(a):
        
    for i in range(len(a)):
                
    return(q)

def counter_elements(a):
      
    for i in range(len(a)):
        if a[i] not in q:
              
            
    return(q)

def string_counter(a):
        
    for i in range(len(a)):
              
    return(q)
 
def factors(n):
      
    for i in range(1,int(n ** 0.5) + 1):
        if n % i == 0: q.append(i); q.append(  )
    return(list(sorted(list(set(q)))))
 
def prime_factors(n):
      
    while n % 2 == 0: q.append(2);     
    for i in range(3,int(n ** 0.5) + 1,2):
        while n % i == 0: q.append(i);     
    if n > 2: q.append(n)
    return(list(sorted(q)))

def transpose(a):
            
    for i in range(len(a)): 
        for j in range(len(a)): 
              
    return(b)

#-----------------------------------------------------------------------#
        
ONLINE_JUDGE = __debug__
if ONLINE_JUDGE:
      
    
    
main()