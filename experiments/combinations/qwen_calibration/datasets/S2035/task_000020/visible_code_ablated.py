"""
Baumkuchen  http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0600
????????? [1, 2, 3, 1, 1, 1] ??????????????????????????¨????????????????????????????????§??????????????????????????????
?????????????°?????????????????????¢???
"""
def createBaseCutting(cuttingPoints):
        
    
    
     
def calculateSizeOfPiece(cutting, cuttingSize):
        
        
        
     
def selectMaxDifference(piece1, piece2, piece3):
    
    
    
     
def rotateLeft(cutting):
    
    
        
    
     
def rotateRight(cutting):
    
    
        
    
     
def expandLeft(cutting, group):
    
    
    [MASK]
     
def expandRight(cutting, group):
    
    
        if index == len(expanded)-1 and expanded[index] == group:
                  
            if otherGroupCount > 1:
                
                
        elif expanded[index] == group:
            
        elif expanded[index] != group and sameGroupCount > 0:
                  
            if otherGroupCount > 1:
                
            
     

    
    
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedLeft[0], expandedLeft[1], expandedLeft[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(expandedRight[0], expandedRight[1], expandedRight[2]):
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedLeft[0], rotatedLeft[1], rotatedLeft[2]):
            
            
        
        
        if selectMaxDifference(base[0], base[1], base[2]) > selectMaxDifference(rotatedRight[0], rotatedRight[1], rotatedRight[2]):
            
    
    
    
    if maxDifference > difference:
        
        
        
    if not nextFlag:
        
