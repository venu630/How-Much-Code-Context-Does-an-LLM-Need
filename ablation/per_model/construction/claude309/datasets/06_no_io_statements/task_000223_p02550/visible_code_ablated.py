import time
startTimeProblem=time.time()

import fileinput, sys, itertools, functools, copy, math
from bisect import *
from heapq import *
from collections import *


def lcm(a, b):  
    return (a*b)/gcd(a, b)

class InputHelper:
    def __init__(self):
        self.myinput = 

    def isLocal(self):
        return not fileinput.isstdin()

    def int(self):
        return int(.rstrip())

    def ints(self):
        return [int(_) for _ in .rstrip().split()]

    def str(self):
        return .rstrip()

    def strs(self):
        return [_ for _ in .rstrip().split()]

class OutputHelper:
    def int(self, a):
            

    def ints(self, a):  
        
    
    def intsNL(self, a):
        for _ in a:
            
    
    def str(self, s):
        

    def strs(self, s):
        

    def strsNL(self, s):
        for st in s:
            

class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

In = InputHelper()
Out = OutputHelper()

######################################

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


######################################

if len(sys.argv)>2 and sys.argv[2]=="TIMEIT":
    fin = (time.time()-startTimeProblem)*1000
    