


class mymath:
    

    def pnum_eratosthenes(self, n):
            
         

        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                    
         

    def pnum_check(self, n):
        if (n==1):
             
        elif (n==2):
             
        else:
            for x in range(2,n):
                if(n % x==0):
                     
             

    def gcd(self, a, b):
        if b == 0:
             
         

    def lcm(self, a, b):
         

    def mul(self, A, B):
         
        for a in A:
            
            for j, row in enumerate(a):
                
            ans.append(c)
         
    
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
             
        else:
             

    def dist(self, A, B):
        
        for i in range(len(A)):
             
        
         

    def abs(self, n):
        if n >= 0:
             
        else:
            


class output:
    def list(self, l):
        
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()







def printA(A):
    
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()




def get_input():
     
    while True:
        try:
            N.append(input())
        except EOFError:
            
     


for S in D:
    
    
    for s in S:
        if s == 'I':
            
        elif s == 'V':
            if temp == 'I':
                
            else:
                
        elif s == 'X':
            if temp == 'I':
                
            else:
                
        [MASK]
        
    print(ans)