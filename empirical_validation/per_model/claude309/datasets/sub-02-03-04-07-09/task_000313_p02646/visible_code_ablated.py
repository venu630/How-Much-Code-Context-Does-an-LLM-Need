import numpy as np
import sys


    """
    args:
        int n: a number of lows to read
    example:
        input   1
        retrun  1

        input   1 2 3
        return  [1,2,3]
        input   1 2 3
                4 
        return  [[1,2,3],
                [4]]
    """
    [MASK]


    """
    args:
        int n: a number of lows to read
    example
        input   1
        retrun  [1]

        input   123
        return  [1,2,3]

        input   123
                4 
        return  [[1,2,3],
                [4]]
    """
             
                 


    """
    args:
        int n: a number of lows to read 
    example:
        input   AA
        retrun  AA

        input   A BBB CC
        return  ["A","BBB","CC"]

        input   A BB CCC
                D
        return  [["A","BBB","CC"],
                ["D"]]
    """
        temp = list(input().split())
             
             
         input()    


    """
    args:
        int n: a number of lows to read 
        example:
            input   A
            retrun  ["A"]

            input   ABC
            return  ["A","B","C"]

            input   ABC
                    D
            return  [["A","B","C"],
                    ["D"]]
    """
             
                 




for i in range(t):
        b = min(b + w, 10 ** 9)
        a = min(a + v, 10 ** 9)
            print("YES")
            sys.exit()
        b = max(b - w, 10 ** 9)
        a = max(a - v, 10 ** 9)
            print("YES")
            sys.exit()

print("NO")