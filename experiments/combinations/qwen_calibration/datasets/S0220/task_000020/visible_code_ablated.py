# coding: utf-8

"""
Baumkuchen  http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0600

????????? [1, 2, 3, 1, 1, 1] ??????????????????????????¨????????????????????????????????§??????????????????????????????
?????????????°?????????????????????¢???
"""
import copy

          
      
      
     

               
               
               
       
    
        
        
        
       

      
      
            
      
     
    
      
      
            
      
     

      
      
    [MASK]
     

      
      
                      
                  
                
              
                      
                  
            
     
    
numberOfLines = int(input())
cuttingPoints = [0 for _ in range(numberOfLines)]
      input()

resultPiece = 100000
maxDifference = 100000
cutting = createBaseCutting(cuttingPoints)
sumOfPiece1, sumOfPiece2, sumOfPiece3 = calculateSizeOfPiece(cutting, cuttingPoints)
       
           
           
              
          
           
              
              
          
           
              
           
           
              
          
           
              
              
          
           
              
        
         
        
    #print("cut={0} pnt={1}\n     p1={2} p2={3} p3={4} ==> {5}".format(cutting, cuttingPoints, sumOfPiece1, sumOfPiece2, sumOfPiece3, difference))
      
          
          
            
        
print(resultPiece)