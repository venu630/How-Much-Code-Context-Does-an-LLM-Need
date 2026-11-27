# -*- coding: utf-8 -*-
"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0120

"""
import sys
from sys import stdin
input = stdin.readline


def calc_width(cakes):
    # ??±????????????????????????(?????????)????????????????????????????????????????¨??????????
        return cakes[0]*2

    prev_r = cakes[0]
    width = prev_r

    for r in cakes[1:]:
        h_diff = abs(prev_r - r)
            width += prev_r
            width += r
            w = ((prev_r + r)**2 - h_diff**2)**0.5
            width += w
        prev_r = r
    width += cakes[-1]

    return width


def main(args):
    for line in sys.stdin:
        data = [int(x) for x in line.strip().split()]
        box_size = data[0]
        temp = data[1:]
        temp.sort()

        min_width = float('inf')
        cake = []
            cakes = temp[:]
            cakes = [temp[1], temp[2], temp[0]]
            cakes = [temp[1] ,temp[-1], temp[0]]
            temp = temp[2:-1]
            tail = True
            small = False
            while temp:
                        cakes.append(temp[0])
                        temp = temp[1:]
                        tail = False
                        cakes.append(temp[-1])
                        temp = temp[:-1]
                        tail = False
                    [MASK]

        result = calc_width(cakes)
        min_width = min(result, min_width)

        temp = data[1:]
        temp.sort()
        cake = []
            cakes = temp[:]
            cakes = [temp[1], temp[0], temp[2]]
            cakes = [temp[-2] ,temp[0], temp[-1]]
            temp = temp[1:-2]
            tail = True
            small = True
            while temp:
                        cakes.append(temp[0])
                        temp = temp[1:]
                        tail = False
                        cakes.append(temp[-1])
                        temp = temp[:-1]
                        tail = False
                        cakes.insert(0, temp[0])
                        temp = temp[1:]
                        small = False
                        tail = True
                        cakes.insert(0, temp[-1])
                        temp = temp[:-1]
                        small = True
                        tail = True
        result = calc_width(cakes)
        min_width = min(result, min_width)



            print('OK')
            print('NA')


from itertools import permutations
def main2(args):
    data = [3, 3, 3, 10, 10]

    p = permutations(data, len(data))


    best_fit = float('inf')
    for cakes in p:
        result = calc_width(cakes)
            best_fit = result
            print(cakes)
            print(result)


    main(sys.argv[1:])