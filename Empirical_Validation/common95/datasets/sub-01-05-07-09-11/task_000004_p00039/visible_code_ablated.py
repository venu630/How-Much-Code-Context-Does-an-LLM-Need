


class mymath:
    pi=3.14159265358979323846264338

    def pnum_eratosthenes(self, n):
        ptable= [0for i in range(n+1)]
        plist= []

            if ptable[i]==0:
                plist.append(i)
                    ptable[j]=1
         

    def pnum_check(self, n):
        if (n==1):
             
        elif (n==2):
             
        else:
                if(n % x==0):
                     
             

    def gcd(self, a, b):
        if b == 0:
             
         

    def lcm(self, a, b):
         

    def mul(self, A, B):
        ans= []
            c=0
                c+=row*B[j]
            ans.append(c)
         
    
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
             
        else:
             

    def dist(self, A, B):
        d=0
            d+= (A[i]-B[i])**2
        d=d**(1/2)
         

    def abs(self, n):
        if n >= 0:
             
        else:
            

mymath = mymath()

class output:
    def list(self, l):
        l=list(l)
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()

output = output()






def printA(A):
    N=len(A)
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()




def get_input():
    N= []
        try:
            N.append(input())
        except EOFError:
            
     

D = get_input()

    ans=0
    temp=''
        if s == 'I':
            ans+=1
        elif s == 'V':
            if temp == 'I':
                ans+=3
            else:
                ans+=5
        elif s == 'X':
            if temp == 'I':
                ans+=8
            else:
                ans+=10
        [MASK]
        temp=s
    print(ans)