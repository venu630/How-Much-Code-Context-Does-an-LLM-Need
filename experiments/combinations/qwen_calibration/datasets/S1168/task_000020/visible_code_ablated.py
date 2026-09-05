# coding: utf-8

"""
Baumkuchen  http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0600

????????? [1, 2, 3, 1, 1, 1] ??????????????????????????¨????????????????????????????????§??????????????????????????????
?????????????°?????????????????????¢???
"""
import copy

def createBaseCutting(cuttingPoints):
        
    
    
    return cutting

def calculateSizeOfPiece(cutting, cuttingSize):
        
        
        
    return sumOfPiece1,sumOfPiece2,sumOfPiece3
    
def selectMaxDifference(piece1, piece2, piece3):
    
    
    
    return max([differenceBetween1And2,differenceBetween1And3,differenceBetween2And3])

def rotateLeft(cutting):
    
    
        
    
    return rotated
    
def rotateRight(cutting):
    
    
        
    
    return rotated

def expandLeft(cutting, group):
    
    
    [MASK]
    return expanded

def expandRight(cutting, group):
    
    
        if index == len(expanded)-1 and expanded[index] == group:
                  
            if otherGroupCount > 1:
                
                break
        elif expanded[index] == group:
            
        elif expanded[index] != group and sameGroupCount > 0:
                  
            if otherGroupCount > 1:
                
            break
    return expanded
    
numberOfLines=int(input())
cuttingPoints = [0 for _ in range(numberOfLines)]
    input()

resultPiece = 100000
maxDifference = 100000
cutting = createBaseCutting(cuttingPoints)
sumOfPiece1, sumOfPiece2, sumOfPiece3 = calculateSizeOfPiece(cutting, cuttingPoints)
    
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedLeft[0], expandedLeft[1], expandedLeft[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedRight[0], expandedRight[1], expandedRight[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            
        
    
    
    #print("cut={0} pnt={1}\n     p1={2} p2={3} p3={4} ==> {5}".format(cutting, cuttingPoints, sumOfPiece1, sumOfPiece2, sumOfPiece3, difference))
    
    if maxDifference > difference:
        
        
        
    if not nextFlag:
        break
print(resultPiece)