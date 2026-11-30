# ... 












 
def cond(m):

    # ... 

            return True
        else:
            return False
 

    que=Heapq([])
    cnt=0
    S=0
    for i in range(N-1):
        if cnt==m:
            test=que.top()
            if beam[i][0]<test:
                que.pop()
                que.push(beam[i][0])
                S+=beam[i][0]-test
        else:
            que.push(beam[i][0])
            S+=beam[i][0]
            cnt+=1
        if cnt==m:
            test=S+data[i+1]
            if test<=0:
                return True
    return False
 
start=0
end=N
while end-start>1:
    test=(end+start)//2
    if cond(test):
        start=test
    else:
        end=test
 

    # ... 

m=start
ans=[0,1]
que=Heapq([])
cnt=0
S=0
if m!=0:

    for i in range(N-1):
        [MASK]

    # ... 

                if B*ans[0]<ans[1]*t:
                    ans=[t,B]
 

    start=[-1]*N
    end=[-1]*N
    que=[]
    trash=[]

    cnt=0
    S=0
    data1=[ide_ele]*N

    data2=[ide_ele]*N
    for i in range(N):
        if cnt==m:
            val,id=que[0]

    # ... 

    for i in range(N):
        test=data[i]
        B=cummin[i]
        if test<=0:
            t=abs(test)
            if B*ans[0]<ans[1]*t:
                ans=[t,B]
    M=min(data)

    for i in range(N):
        if beam[i][0]-beam[i][1]>0:
            temp=M+beam[i][0]-beam[i][1]
            if temp<=0:
                temp=abs(temp)
                B=beam[i][1]
                if B*ans[0]<ans[1]*temp:
                    ans=[t,B]
 

p,q=ans
res=[q*m+p,N*q]
from math import gcd
g=gcd(res[0],res[1])
print(res[0]//g,res[1]//g)