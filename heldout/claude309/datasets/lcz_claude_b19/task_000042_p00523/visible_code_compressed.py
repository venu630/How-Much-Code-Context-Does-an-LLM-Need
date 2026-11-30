# coding: utf-8

"""
Baumkuchen  http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0600

????????? [1, 2, 3, 1, 1, 1] ??????????????????????????¨????????????????????????????????§??????????????????????????????
?????????????°?????????????????????¢???
"""
import copy

# ... 



def calculateSizeOfPiece(cutting, cuttingSize):
    sumOfPiece1 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 1])
    sumOfPiece2 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 2])
    sumOfPiece3 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 3])
    return sumOfPiece1, sumOfPiece2, sumOfPiece3

# ... 





def expandLeft(cutting, group):
    expanded = copy.deepcopy(cutting)
    sameGroupCount = 0
    [MASK]
    return expanded


 
def expandRight(cutting, group):

    # ... 

        elif expanded[index] == group:
            sameGroupCount += 1
        elif expanded[index] != group and sameGroupCount > 0:
            otherGroupCount = len([i for i in expanded if i == expanded[index]])
            if otherGroupCount > 1:
                expanded[index] = group
            break
    return expanded
    

numberOfLines = int(input())
cuttingPoints = [0 for _ in range(numberOfLines)]
for readLine in range(numberOfLines):
    cuttingPoints[readLine] = int(input())
 

resultPiece = 100000
maxDifference = 100000
cutting = createBaseCutting(cuttingPoints)
sumOfPiece1, sumOfPiece2, sumOfPiece3 = calculateSizeOfPiece(cutting, cuttingPoints)
while True:

    base = calculateSizeOfPiece(cutting, cuttingPoints)
    for group in range(1, 4):
        proc = expandLeft(cutting, group)
        expandedLeft = calculateSizeOfPiece(proc, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedLeft[0], expandedLeft[1], expandedLeft[2]):
            cutting = proc
        proc2 = rotateLeft(proc)

        rotatedLeft = calculateSizeOfPiece(proc2, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            cutting = proc2
            proc = proc2

    # ... 

    sumOfPiece1, sumOfPiece2, sumOfPiece3 = calculateSizeOfPiece(cutting, cuttingPoints)
    difference = selectMaxDifference(sumOfPiece1, sumOfPiece2, sumOfPiece3)
    #print("cut={0} pnt={1}\n     p1={2} p2={3} p3={4} ==> {5}".format(cutting, cuttingPoints, sumOfPiece1, sumOfPiece2, sumOfPiece3, difference))
    nextFlag = False

    if maxDifference > difference:
        maxDifference = difference
        nextFlag = True
        resultPiece = min([sumOfPiece1, sumOfPiece2, sumOfPiece3])
    if not nextFlag:
        break
print(resultPiece)