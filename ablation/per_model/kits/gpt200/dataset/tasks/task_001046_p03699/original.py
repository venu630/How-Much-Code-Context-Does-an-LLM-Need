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


arr_result = []
for v in range(1, 1 + n):
    
    arr_result.append(int(arr_data[v][0]))
    
arr_result_desc = sorted(arr_result, reverse=True)    
#print(arr_result_desc)




ngsum = 0


#for v in arr_result_desc:
#
##    print(mysum,v,ngsum)
#    if (mysum + v + ngsum) % 10 != 0:
#        
#        
##        print("true")
#        mysum += v 
#        mysum+=ngsum
#        ngsum=0
#        
#    else:
#        
#        
#        ngsum += v
    
chkflg=True

step=0
while chkflg:
    
    mysum = 0
    cnt=len(arr_result_desc)-step
    
#    print(cnt)
    
    if cnt==0:
        
        break
        
    else:
    
        for i in range(0,cnt):

            mysum+=arr_result_desc[i]


        else:


#            print(mysum)
            if mysum%10!=0:

                chkflg=False

            else:

                step+=1
        
        
        
print(mysum)
