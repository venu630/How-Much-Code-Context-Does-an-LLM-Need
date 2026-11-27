 input()
 input()
 input()
 input()
 input()   
 input()   
 input()   
 input()   
print(arg);
print("Yes");
print("No");
exit()
print(arg);exit()
print("Yes");exit()
print("No");exit()
 
 
  if(len(kaijo_memo) > n):
     
  if(len(kaijo_memo) == 0):
    kaijo_memo.append(1)
    kaijo_memo.append(kaijo_memo[-1]*len(kaijo_memo)%MOD)
   
  if(len(gyaku_kaijo_memo) > n):
     
  if(len(gyaku_kaijo_memo) == 0):
    gyaku_kaijo_memo.append(1)
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1]*pow(len(gyaku_kaijo_memo),MOD-2,MOD)%MOD)
   
  if(n == r):
     
  if(n < r or r < 0):
     
  ret=1
  ret=ret*kaijo(n)%MOD
  ret=ret*gyaku_kaijo(r)%MOD
  ret=ret*gyaku_kaijo(n-r)%MOD
   
  arr= []
  temp=n
    if temp%i==0:
      cnt=0
        cnt+=1
        temp//=i
      arr.append([i,cnt])
  if temp!=1:
    arr.append([temp,1])
  if arr==[]:
    arr.append([n,1])
   
  divisors= []
    if n % i == 0:
      divisors.append(i)
      if i != n // i: 
        divisors.append(n//i)
   
  max=int(math.sqrt(N))
  seachList= [i for i in range(2,N+1)]
  primeNum= []
    primeNum.append(seachList[0])
    tmp=seachList[0]
    seachList= [i for i in seachList if i%tmp!=0]
  primeNum.extend(seachList)
   
        a,b=b,a%b
     
      
  count=0
    n&=n-1
    count+=1
   
  if X//n:
     
   
       
  count=0
    n//=a
    count+=1
   
  a=i*W
  if H-i>=2:
    b= ((H-i)//2)*W
    c=-(-(H-i)//2)*W
    ans=min(ans,max(a,b,c)-min(a,b,c))
  if W >= 2:
    b= (W//2)*(H-i)
    c=-(-W//2)*(H-i)
    ans=min(ans,max(a,b,c)-min(a,b,c))
[MASK]
print(ans)