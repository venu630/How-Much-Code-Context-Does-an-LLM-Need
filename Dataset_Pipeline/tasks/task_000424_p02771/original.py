import math
import sys
import bisect

def bisectf_left(f,val,start,end):
    fs = f(start)
    if val <= fs:
        return start
    fe = f(end-1)
    if fe < val:
        return end    
    # Now fs < val and val <= fe

    while True:
        if (end - start) <= 2:
            return end - 1
        mid = (start + end )// 2 
        fm = f(mid)
        if val <= fm :
            end = mid + 1
        else: 
            start = mid
        continue

def bisectf_right(f,val,start,end):
    if start == end:
        return start 
    fs = f(start)
    if val < fs:
        return start
    fe = f(end-1)
    if fe <= val:
        return end
    # Now fs <= val and val < fe 
    while True:
        # print(start,end)
        if (end - start) <= 2:
            return end - 1
        mid = (start + end )// 2 
        fm = f(mid)
        if fm > val:
            end = mid + 1
        else:
            start = mid
        continue

def bisectf_bool(f,start,end):
    if start == end:
        return start 
    fs = f(start)
    if fs == True:
        return start
    fe = f(end-1)
    if fe == False:
        return end
    # Now fs == False and  fe == True 
    while True:
        # print(start,end)
        if (end - start) <= 2:
            return end - 1
        mid = (start + end )// 2 
        fm = f(mid)
        if fm == True:
            end = mid + 1
        else:    
            start = mid
        continue

(N,K) = list(map(int,input().split()))
A  = list(map(int,input().split()))
A.sort()
# print(N,K,A)

pm = bisect.bisect_left(A,0)
pz = bisect.bisect_right(A,0)
# print(pm,pz)

minus = list(map(lambda x: -x,A[0:pm]))
minus.sort()
plus = A[pz:]

numminus = pm 
numzero = pz - pm 
numplus = len(A) - pz 

# print(numzero,minus,plus)


def larger(ii):
    global basenum
    # global limit
    return limit < basenum * A[ii] 

def smaller_or_equal(ii):
    global basenum
    global limit
    return limit >= basenum * A[ii] 

limit = 0 

def count(u):
    # Count combination whose muliply is less than equal x 
    global limit
    global basenum
    ans = 0
    # print("count",u)
    for i in range(0,len(A)):
        # print("count",u,i)
        global basenum    
        if A[i] < 0:
            limit = u
            basenum = A[i]
            x = bisectf_bool(smaller_or_equal,0,i)
            #for j in range(x,i):
            #    print(x)
            #    print(A[i],"*",A[j])
            ans = ans + i - x 
        elif A[i] == 0:
            if x>= 0:
                ans = ans + i
        else:
            # global limit
            limit = u
            # print("set limit",limit,i)
            basenum = A[i]
            x = bisectf_bool(larger,0,i)
            #for j in range(0,x):
            #    print(A[i],"*",A[j])
            # print("basenum",basenum,x,i-x)
            ans = ans + x
    return ans

def fl(x):
    global kk
    return count(x) >= kk

kk = K

#for i in range(-13,11):
#    print(i,count(i))
hoge = bisectf_bool(fl,-10**18,10**18)
print(hoge)
