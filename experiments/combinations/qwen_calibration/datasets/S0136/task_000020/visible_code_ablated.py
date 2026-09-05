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
               
               
               
    return sumOfPiece1, sumOfPiece2, sumOfPiece3
    
def selectMaxDifference(piece1, piece2, piece3):
        
        
        
    return max([differenceBetween1And2, differenceBetween1And3, differenceBetween2And3])

def rotateLeft(cutting):
      
      
    for index in range(1, len(rotated)):
            
      
    return rotated
    
def rotateRight(cutting):
      
      
    for index in reversed(range(1, len(rotated))):
            
      
    return rotated

def expandLeft(cutting, group):
      
      
    [MASK]
    return expanded

def expandRight(cutting, group):
      
      
    for index in range(len(expanded)):
                      
                  
                break
              
                      
                  
            break
    return expanded
    
numberOfLines = int(input())
cuttingPoints = [0 for _ in range(numberOfLines)]
for readLine in range(numberOfLines):
      input()

resultPiece = 100000
maxDifference = 100000
cutting = createBaseCutting(cuttingPoints)
sumOfPiece1, sumOfPiece2, sumOfPiece3 = calculateSizeOfPiece(cutting, cuttingPoints)
while True:
       
    for group in range(1, 4):
           
           
              
          
           
              
              
          
           
              
           
           
              
          
           
              
              
          
           
              
        
         
        
    #print("cut={0} pnt={1}\n     p1={2} p2={3} p3={4} ==> {5}".format(cutting, cuttingPoints, sumOfPiece1, sumOfPiece2, sumOfPiece3, difference))
      
          
          
            
        break
print(resultPiece)