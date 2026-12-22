







def I():  input()
def S():  input()
def IL():  input()
def SL():  input()
def ILs(n):  input()   
def SLs(n):  input()   
def ILL(n):  input()   
def SLL(n):  input()   

def P(arg): print(arg);
def Y(): print("Yes");
def N(): print("No");
def E(): exit()
def PE(arg): print(arg);exit()
def YE(): print("Yes");exit()
def NE(): print("No");exit()

def DD(arg):  


def inv(n):  

def kaijo(n):
     
    kaijo_memo.append(1)
    kaijo_memo.append(kaijo_memo[-1]*len(kaijo_memo)%MOD)
   

def gyaku_kaijo(n):
     
    gyaku_kaijo_memo.append(1)
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1]*pow(len(gyaku_kaijo_memo),MOD-2,MOD)%MOD)
   

def nCr(n,r):
     
     
  ret=1
  ret=ret*kaijo(n)%MOD
  ret=ret*gyaku_kaijo(r)%MOD
  ret=ret*gyaku_kaijo(n-r)%MOD
   

def factorization(n):
  arr= []
  temp=n
      cnt=0
        cnt+=1
        temp//=i
      arr.append([i,cnt])
    arr.append([temp,1])
    arr.append([n,1])
   

def make_divisors(n):
  divisors= []
      divisors.append(i)
        divisors.append(n//i)
   

def make_primes(N):
  max=int(math.sqrt(N))
  seachList= [i for i in range(2,N+1)]
  primeNum= []
    primeNum.append(seachList[0])
    tmp=seachList[0]
    seachList= [i for i in seachList if i%tmp!=0]
  primeNum.extend(seachList)
   

def gcd(a, b):
        a,b=b,a%b
     

def lcm(a, b):
      

def count_bit(n):
  count=0
    n&=n-1
    count+=1
   

def base_10_to_n(X, n):
     
   

def base_n_to_10(X, n):
       

def int_log(n, a):
  count=0
    n//=a
    count+=1
   



  a=i*W
    b= ((H-i)//2)*W
    c=-(-(H-i)//2)*W
    ans=min(ans,max(a,b,c)-min(a,b,c))
    b= (W//2)*(H-i)
    c=-(-W//2)*(H-i)
    ans=min(ans,max(a,b,c)-min(a,b,c))
[MASK]
print(ans)