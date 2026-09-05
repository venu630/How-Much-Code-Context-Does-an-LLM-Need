# -*- coding: utf-8 -*-
import pdb
import sys,math,time

#Debug=True
Debug=False
nmax=1000000
#unit_cost = [500,305,260,129]
#total_cost = 15000
#unit_cost = [12,9,5]
#total_cost = 200909
unit_cost = []
total_cost=0
primes=[]
pmax=-1

def ip(f,g):
    s=0
    for i in zip(f,g):
        s += i[0]*i[1]
    return(s)
            
def prime():
    fl = [True for _ in range(nmax+1)]
    yield 2
    yield 3
    k=5
    while k < nmax:
        if fl[k]:
            yield(k)
            for i in range(k+k, nmax+1, k):
                fl[i] = False
        k += 2            

def cost_gen1(money, lvl=0, lst=[]):
    uc = unit_cost[lvl]
    def cost_gen1(money, lvl=0, lst=[]):
        uc = unit_cost[lvl]
        if lvl == len(unit_cost) - 1:
            # Base case: last unit cost
            max_count = money // uc
            for count in range(max_count, -1, -1):
                yield count * uc
        else:
            # Recursive case: try all possible counts for current unit cost
            max_count = money // uc
            for count in range(max_count, -1, -1):
                remaining = money - count * uc
                # Recursively generate sums for remaining unit costs
                for sub_sum in cost_gen1(remaining, lvl + 1, lst + [count]):
                    yield count * uc + sub_sum

def check_mutually_prime(v):
    s = min(v)
    for i in range(2,s+1):
        if sum(map(lambda x:x%i, v))==0:
            return False
    return True
    
def main():
    global unit_cost, total_cost, primes, pmax
    if not Debug:
        fh=sys.stdin
    else:
        #fh=open('vol2_0202b.txt', 'r')
        fh=open('vol2_0202.txt', 'r')
        pdb.set_trace()
    if True:
        primes=[x for x in prime() if x<nmax+1]
    else:
        for i in prime():
            primes.append(i)
            if i >= nmax:
                break
    while True:
        m, total_cost = list(map(int, fh.readline().strip().split()))
        if m==0 and total_cost==0:
            break
        v=[]
        for _ in range(m):
            v.append(int(fh.readline()))
        unit_cost = sorted(v, reverse=True)   # 大きい順
        # 互いに素(relative prime)、でないときの処理
        if not check_mutually_prime(unit_cost):
            print('NA')
            continue
        t0=time.time()
        p=[]
        pmax=-1
        gen=cost_gen1(total_cost, 0)
        for i in gen:
            if i > pmax and i in primes:
                p.append(i)
                pmax=max(p)
                if pmax==total_cost:
                    break
        print(max(p))
            
        if Debug:
            print('t=', time.time()-t0)
    fh.close()
	            
if __name__ == "__main__":
    main()

