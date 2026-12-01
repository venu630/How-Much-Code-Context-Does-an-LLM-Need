import itertools, copy
A, B = [], []
N, M = (int(x) for x in input().split())
for i in range(N):
    a, b = (int(x) for x in input().split())
    A.append(a)
    B.append(b)

Max = 0
for i in range(N):
    Max += A[i] * B[i]

def SumOfList(list):
    ret = 0
    for i in list:
        ret += i
    return ret

def TotalFee(list):
    ret, index = 0, 0
    for z in list:
        ret += A[index] * z
        index += 1
    return ret

def DivToList(divList):
    temp = 0
    retList = []
    for x in divList:
        if x == 1:
            retList.append(temp)
            temp = 0
        elif x == 0:
            temp += 1
    retList.append(temp)
    return retList

def DivisionChecker(divList):
    temp, index = 0, 0
    List = DivToList(divList)
    checker = True
    for x in List:
        if x > B[index]:
            checker = False
            break
        else:
            index += 1
    return checker

def SwapEndOfDivList(divList):
    retList = divList
    Length = len(divList)
    j = Length - 1
    if divList[j] == 1:
        for i in range(1, Length):
            j += -1
            if divList[j] == 1:
                continue
            else:
                break
    if divList[j] == 0:
        for i in range(1, Length):
            j += -1
            if divList[j] == 0:
                continue
            else:
                retList[j] = 0
                retList[j+1] = 1
                break
    return retList

def AllDivList(X, Y):
    retList, tempDivList, EndDivList = [], [], []
    for i in range(X-1):
        tempDivList.append(1)
    for j in range(Y):
        tempDivList.append(0)
        EndDivList.append(0)
    for i in range(X-1):
        EndDivList.append(1)
    while True:
        if DivisionChecker(tempDivList) == True:
            CopiedList = copy.copy(tempDivList)
            retList.append(CopiedList)
        tempDivList = SwapEndOfDivList(tempDivList)
        if not tempDivList == EndDivList:
            if DivisionChecker(tempDivList) == True:
                CopiedList = copy.copy(tempDivList)
                retList.append(CopiedList)
            break
    return retList

#list of all l such that SumOfList(l) == M
List = []
for l in AllDivList(N, M):
    List.append(DivToList(l))


for l in List:
    if TotalFee(l) < Max:
        Max = TotalFee(l)

print(Max)