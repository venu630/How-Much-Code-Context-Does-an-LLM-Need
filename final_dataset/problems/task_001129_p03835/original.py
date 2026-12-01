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

#maxvalue
k = int(arr_data[0][0])

#sumvalue
s = int(arr_data[0][1])


#print(k,s)

cnt = 0
    
x = 0
while x <= k:

    if x>s:
        
        break
        
    y = 0
    while y<=k:
        
        if y>s:
        
            break
        
        z=0
        while z<=k:
    
            
            if z>s:
                
                break
#            print(x,y,z)
            
            if x + y + z == s:
                
                cnt += 1
        
            z+=1
            
        y+=1
    
    x+=1

print(cnt)
    
    
#    while(y <= k):
#    
#        while(z <= k):
#        
#            print(x, y, z)
#        

#                
#            z =  + 1        
#            
#        y =  + 1    

#    x =  + 1                
                

                