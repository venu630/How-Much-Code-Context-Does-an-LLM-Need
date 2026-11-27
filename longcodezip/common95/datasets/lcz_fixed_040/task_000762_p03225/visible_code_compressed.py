#! /usr/bin/env python
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
 

"""
tenka1-2018 E
"""
 

from itertools import product
from itertools import combinations
 

h, w = map(int, input().split())
slili = [list(input()) for i in range(h)]
 
coinsetli = [set() for i in range(h+w)]
for i, j in product(range(h), range(w)):
    if slili[i][j] == '#':
        coinsetli[i+j+1].add(j-i)
 
jmin = -304
jmin2 = jmin+2
 

# ... 


coinlili = [[] for i in range(len(coinsetli))]
for i in range(len(coinsetli)):
    tt = (i % 2) - 1


 
    def rescale(x):
        return (x-jmin2-tt)//2
    coinlili[i] = sorted(list(map(rescale, coinsetli[i])))
 


ansdouble = 0
[MASK]

 
# repeat after reversing along the vertical axis
for i in range(h):
    slili[i].reverse()
 
coinsetli = [set() for i in range(h+w)]
for i, j in product(range(h), range(w)):
    if slili[i][j] == '#':
        coinsetli[i+j+1].add(j-i)
 

    # ... 
