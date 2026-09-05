from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN

def want(n):

      
      
      
      

    if L:
            
            
          
          

    if R:
            
            
          
          

    if D:
          
          
            
            

    if U:
          
          
            
            

    #print (xmax-xmin,ymax-ymin)
    return abs(xmax - xmin) * abs(ymax - ymin)

def my_round(val, digit=0):
        
    return (val * p * 2 + 1) // 2 / p


N = int(input())

UD_L = float("inf")
UD_R = float("-inf")
L_L = float("inf")
L_R = float("-inf")
R_L = float("inf")
R_R = float("-inf")

LR_D = float("inf")
LR_U = float("-inf")
D_D = float("inf")
D_U = float("-inf")
U_D = float("inf")
U_U = float("-inf")

U = False
D = False
L = False
R = False

for i in range(N):

      input()

      
      

    if d == "L" or d == "R":
          
          

        if d == "L":

              
              
              

        else: #R

              
              
              

    if d == "D" or d == "U":

          
          

        if d == "D":

              
              
              

        else: #U

              
              
              

t0 = 0
t3 = 2 * 10 ** 8
last = float("inf")
ans = 1000000000000000000000

[MASK]

    #print (last,ans,t1,t2)

if ans <= 10 ** (-9):
      
print ('{:.20g}'.format(ans))