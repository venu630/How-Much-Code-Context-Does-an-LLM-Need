import math
import sys

def getinputdata():

    # 配列初期化
    array_result = []
    
    data = input()

    
    array_result.append(data.split(" "))

    flg = 1

    try:


        while flg:

            data = input()

            array_temp = []

            if(data != ""):
                
                array_result.append(data.split(" "))

                flg = 1

            else:

                flg = 0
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
    
    if(v>=2 and a is None):
    
    
#        print("--chk01")
        a=k
        
    elif(v>=2 and a is not None and b is None):
    
#        print("--chk02")
        b=k
        menseki02=a*b
    
    if(v>=4 and menseki01 is None):
        
        menseki01=k*k
        
#print(menseki01,menseki02,a,b)        
if menseki01 is None and menseki02 is None:
     
     print(0)


elif menseki01 is None and menseki02 is not None:

     print(menseki02)

elif menseki01 is not None and menseki02 is None:
     
    
     print(menseki01)

elif menseki01 is not None and menseki02 is not None:
     
    
    if menseki01 <= menseki02:

        print(menseki02)
        
    else:
        print(menseki01)

