import math
import sys

def getinputdata():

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


arr_result = []
for v in range(1, 1 + n):
    
    arr_result.append(int(arr_data[v][0]))
    
arr_result_desc = sorted(arr_result, reverse=True)    




ngsum = 0


    
chkflg=True

step=0
while chkflg:
    
    mysum = 0
    cnt=len(arr_result_desc)-step
    
    
    if cnt==0:
        
        break
        
    else:
    
        for i in range(0,cnt):

            mysum+=arr_result_desc[i]


        else:


            if mysum%10!=0:

                chkflg=False

            else:

                step+=1
        
        
        
print(mysum)