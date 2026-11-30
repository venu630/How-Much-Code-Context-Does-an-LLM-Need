# ... 








def expandLeft(cutting, group):
    expanded = copy.deepcopy(cutting)
    sameGroupCount = 0
    [MASK]
    return expanded


 
def expandRight(cutting, group):

    # ... 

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

    if maxDifference > difference:
        maxDifference = difference
        nextFlag = True
        resultPiece = min([sumOfPiece1, sumOfPiece2, sumOfPiece3])
    if not nextFlag:
        break
print(resultPiece)