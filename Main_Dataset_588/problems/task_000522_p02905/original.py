#! /usr/bin/env python3

### @file lcm.py
### @brief
### @author Yusuke Matsunaga (松永 裕介)
###
### Copyright (C) 2019 Yusuke Matsunaga
### All rights reserved.

from fractions import Fraction

magic_number = 998244353
max_num = 1000001
np_mark = [ False for i in range(max_num) ]
primes = []
for i in range(2, max_num) :
    if np_mark[i] :
        continue
    for j in range(i * 2, max_num, i) :
        np_mark[j] = True

for i in range(2, max_num) :
    if not np_mark[i] :
        primes.append(i)


def factoring(val) :
    ans = []
    for prime in primes :
        val1 = val
        c = 0
        while (val1 % prime) == 0 :
            c += 1
            val1 /= prime
        if c > 0 :
            ans.append( (prime, c) )
    return ans


n = int(input())

tmp_list = input().split()
A = [ int(tmp) for tmp in tmp_list ]

# 出現回数と最大値を求める．
h = dict()
max_val = 0
for val in A :
    if val not in h :
        h[val] = 0
    h[val] += 1
    if max_val < val :
        max_val = val

W = dict()
W[1] = Fraction(1, 1)

ans = Fraction(0)
for x in range(1, max_val + 1) :
    val = 0
    for val1 in range(x, max_val + 1, x) :
        if val1 not in h :
            continue
        h1 = h[val1]
        val2_sum = 0
        for val2 in range(val1 + x, max_val + 1, x) :
            if val2 in h :
                val2_sum += h[val2] * val2
        val += val1 * h1 * val2_sum
        if h1 >= 2 :
            val += val1 * val1 * ((h1 * (h1 - 1)) // 2)
    if val == 0 :
        continue

    # W[x] の計算を行う．
    #print('W[{}] = '.format(x), end = '')
    if x > 1 :
        fac = factoring(x)
        nf = len(fac)
        n_array = [ c for p, c in fac ]
        w = Fraction(1, x)
        c_array = [ 0 for i in range(nf) ]
        while True :
            index = 1
            for j in range(nf) :
                c = c_array[j]
                if c == 0 :
                    continue
                prime, dummy = fac[j]
                for k in range(c) :
                    index *= prime
            done = False
            for j in range(nf) :
                c_array[j] += 1
                if c_array[j] <= n_array[j] :
                    break
                c_array[j] = 0
            else :
                break
            w -= W[index]
        W[x] = w
    #print(W[x])
    ans += W[x] * Fraction(val)

ans = ans % magic_number

print(ans)
