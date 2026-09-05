# coding: utf-8

"""
Baumkuchen  http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0600

????????? [1, 2, 3, 1, 1, 1] ??????????????????????????¨????????????????????????????????§??????????????????????????????
?????????????°?????????????????????¢???
"""
import copy

def createBaseCutting(cuttingPoints):
    cutting = [1 for _ in range(len(cuttingPoints))]
    cutting[1] = 2
    cutting[2] = 3
    return cutting

def calculateSizeOfPiece(cutting, cuttingSize):
    sumOfPiece1 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 1])
    sumOfPiece2 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 2])
    sumOfPiece3 = sum([cuttingSize[i] for i, x in enumerate(cutting) if x == 3])
    return sumOfPiece1, sumOfPiece2, sumOfPiece3
    
def selectMaxDifference(piece1, piece2, piece3):
    differenceBetween1And2 = abs(piece1 - piece2)
    differenceBetween1And3 = abs(piece1 - piece3)
    differenceBetween2And3 = abs(piece2 - piece3)
    return max([differenceBetween1And2, differenceBetween1And3, differenceBetween2And3])

def rotateLeft(cutting):
    rotated = copy.deepcopy(cutting)
    first = rotated[0]
    for index in range(1, len(rotated)):
        rotated[index - 1] = rotated[index]
    rotated[len(rotated)-1] = first
    return rotated
    
def rotateRight(cutting):
    rotated = copy.deepcopy(cutting)
    last = rotated[len(rotated)-1]
    for index in reversed(range(1, len(rotated))):
        rotated[index] = rotated[index - 1]
    rotated[0] = last
    return rotated

def expandLeft(cutting, group):
    expanded = copy.deepcopy(cutting)
    sameGroupCount = 0
    def expandLeft(cutting, group):
        expanded = copy.deepcopy(cutting)
        sameGroupCount = 0
        for index in range(len(expanded)-1, -1, -1):
            if index == 0 and expanded[index] == group:
                otherGroupCount = len([i for i in expanded if i == expanded[-1]])
                if otherGroupCount > 1:
                    expanded[-1] = group
                    break
            elif expanded[index] == group:
                sameGroupCount += 1
            elif expanded[index] != group and sameGroupCount > 0:
                otherGroupCount = len([i for i in expanded if i == expanded[index]])
                if otherGroupCount > 1:
                    expanded[index] = group
                break
        return expanded
    return expanded

def expandRight(cutting, group):
    expanded = copy.deepcopy(cutting)
    sameGroupCount = 0
    for index in range(len(expanded)):
        if index == len(expanded)-1 and expanded[index] == group:
            otherGroupCount = len([i for i in expanded if i == expanded[0]])
            if otherGroupCount > 1:
                expanded[0] = group
                break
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
        proc2 = rotateRight(proc)
        rotatedRight = calculateSizeOfPiece(proc2, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            cutting = proc2
        proc = expandRight(cutting, group)
        expandedRight = calculateSizeOfPiece(proc, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedRight[0], expandedRight[1], expandedRight[2]):
            cutting = proc
        proc2 = rotateLeft(proc)
        rotatedLeft = calculateSizeOfPiece(proc2, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            cutting = proc2
            proc = proc2
        proc2 = rotateRight(proc)
        rotatedRight = calculateSizeOfPiece(proc2, cuttingPoints)
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            cutting = proc2
        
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
