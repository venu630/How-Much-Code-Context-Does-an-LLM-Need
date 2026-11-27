#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():   sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():  sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
     
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
     
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
     
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
     
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    def parse_hash(s,i):
        if s[i] == "[":
            i += 1
            op,i = parse_op(s,i)
            h1,i = parse_hash(s,i)
            h2,i = parse_hash(s,i)
            i += 1
             
        else:
             

    def parse_op(s,i):
         

    def parse_letter(s,i):
         

    def calc(op,h1,h2):
        if op == "+":
             
        elif op == "*":
             
        else:
             

    while 1:
        s = S()
        if s[0] == ".":
            
        t = S()
        n = len(s)
        s0 = [s[i] for i in range(n)]
        for i in range(n):
            if s0[i] == "a":
                s0[i] = int(t[0])
            elif s0[i] == "b":
                s0[i] = int(t[1])
            elif s0[i] == "c":
                s0[i] = int(t[2])
            elif s0[i] == "d":
                s0[i] = int(t[3])
        p = parse_hash(s0,0)[0]
        ans = 0
        for a in range(10):
            [MASK]
        print(p,ans)

    

#B
def B():
    

#C
def C():
    

#D
def D():
    

#E
def E():
    

#F
def F():
    

#G
def G():
    

#H
def H():
    

#I
def I_():
    

#J
def J():
    

#Solve
if __name__ == "__main__":
    A()