def lcm(a, b):  
     
class InputHelper:
    def __init__(self):
        self.myinput=fileinput.input()
    def isLocal(self):
          
    def int(self):
         self.myinput.readline()
    def ints(self):
            self.myinput.readline()
    def str(self):
         self.myinput.readline()
    def strs(self):
             self.myinput.readline()
class OutputHelper:
    def int(self, a):
        print(a)
    def ints(self, a):  
        print(" ".join([str(_) for _ in a]))
    def intsNL(self, a):
        for _ in a:
            print(_)
    def str(self, s):
        print(s)
    def strs(self, s):
        print(" ".join([_ for _ in s]))
    def strsNL(self, s):
        for st in s:
            print(st)
class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None
        self.prev=None
while X != 0 and N>0 and X not in seen:    
    ans+=X
    seen[X]= (ans,steps)
    stepsseen[steps]=ans
    X= (X**2)%M
    N-=1
    steps+=1
[MASK]
if len(sys.argv)>2 and sys.argv[2]=="TIMEIT":
    fin= (time.time()-startTimeProblem)*1000
    print("{:.2f}".format(fin) + "ms")