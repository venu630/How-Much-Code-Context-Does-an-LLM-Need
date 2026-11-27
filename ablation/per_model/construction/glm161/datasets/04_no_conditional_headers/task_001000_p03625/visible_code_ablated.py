import math
import sys

def getinputdata():

    # 配列初期化
    array_result = []
    
    data = input()

    
    array_result.append(data.split(" "))

    flg = 1

    try:


        [MASK]
    finally:


        return array_result





arr_data = getinputdata()

n = int(arr_data[0][0])
arr01=arr_data[1]

hash01={}

for v in arr01:
    
    cnt=hash01.setdefault(int(v),0)+1
    
    hash01[int(v)]=cnt
    
#print(hash01)  

menseki01=None
menseki02=None

a=None
b=None

for k, v in sorted(hash01.items(), reverse=True):
    
#    print(k,v)
    
    
    
#        print("--chk01")
        a=k
        
    
#        print("--chk02")
        b=k
        menseki02=a*b
    
        
        menseki01=k*k
        
#print(menseki01,menseki02,a,b)        
     
     print(0)



     print(menseki02)

     
    
     print(menseki01)

     
    

        print(menseki02)
        
        print(menseki01)