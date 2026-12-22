import time
startTimeProblem=time.time()

import fileinput, sys, itertools, functools, copy, math
from bisect import *
from heapq import *
from collections import *


      

        self.myinput = fileinput.input()

          

         self.myinput.readline()

             self.myinput.readline()

         self.myinput.readline()

             self.myinput.readline()

        print(a)    

        print(" ".join([str(_) for _ in a]))
    
        for _ in a:
            print(_)
    
        print(s)

        print(" ".join([_ for _ in s]))

        for st in s:
            print(st)

        self.val = val
        self.next = None
        self.prev = None

In = InputHelper()
Out = OutputHelper()


N, X, M = In.ints()

ans = 0
steps = 1
seen = dict()
stepsseen = dict()
stepsseen[0] = 0

while X != 0 and N>0 and X not in seen:    
    ans += X
    seen[X] = (ans, steps)
    stepsseen[steps] = ans
    X = (X**2)%M
    N-=1
    steps+=1


[MASK]



if len(sys.argv)>2 and sys.argv[2]=="TIMEIT":
    fin = (time.time()-startTimeProblem)*1000
    print("{:.2f}".format(fin) + "ms")