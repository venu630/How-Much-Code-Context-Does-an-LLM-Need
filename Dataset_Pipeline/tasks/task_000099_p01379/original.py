#!/usr/bin/python
# -*- coding: utf-8 -*-

from random import random
import sys

# 再帰の最大回数を設定
LIMIT = 100000
sys.setrecursionlimit(LIMIT)

LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)
NONE = (0, 0)

def main():
    # 入力
    (R, C) = map(int, raw_input().split())
    data = [raw_input() for x in xrange(R)]
    print(defunga(data, R, C))

def defunga(data, R, C):
    mem = [0]
    memoize = set()

    def nextState(operator, state):
        if operator == '<':
            return LEFT
        elif operator == '>':
            return RIGHT
        elif operator == '^':
            return UP
        elif operator == 'v':
            return DOWN
        elif operator == '_':
            if mem[0] == 0:
                return RIGHT
            else:
                return LEFT
        elif operator == '|':
            if mem[0] == 0:
                return DOWN
            else:
                return UP
        elif operator == '.':
            return state
        elif operator == '+':
            if mem[0] == 15:
                mem[0] = 0
            else:
                mem[0] += 1
            return state
        elif operator == '-':
            if mem[0] == 0:
                mem[0] = 15
            else:
                mem[0] -= 1
            return state
        else:
            mem[0] = int(operator)
        return state
    
    @tail_recursive
    def searchStop(xy, state):
        operator = data[xy[1]][xy[0]]
        if operator == '@':
            return 'YES'

        if operator == '?':
            ret = [searchStop(moveXY(xy, x), x) for x in [RIGHT, LEFT, UP, DOWN]]
            if 'YES' in ret:
                return 'YES'
            else:
                return 'NO'

        if (xy, state, mem[0]) in memoize:
            return 'NO'
        memoize.add((xy, state, mem[0]))

        next_state = nextState(operator, state)
        next_xy = moveXY(xy, next_state)
        return searchStop(next_xy, next_state)

    def moveXY(xy, next_state):
        return xychech(*map(sum, zip(xy, next_state)))

    def xychech(x, y):
        x_ = x
        y_ = y

        if x < 0:
            x_ = x + C
        elif x >= C:
            x_ = x - C

        if y < 0:
            y_ = y + R
        elif y >= R:
            y_ = y - R
        return (x_, y_)

    return searchStop((0, 0), RIGHT)

class tail_recursive(object):

    def __init__(self, func):
        self.func = func
        self.firstcall = True
        self.CONTINUE = object()

    def __call__(self, *args, **kwd):
        if self.firstcall:
            func = self.func
            CONTINUE = self.CONTINUE
            self.firstcall = False
            try:
                while True:
                    result = func(*args, **kwd)
                    if result is CONTINUE: # update arguments
                        args, kwd = self.argskwd
                    else: # last call
                        return result
            finally:
                self.firstcall = True
        else: # return the arguments of the tail call
            self.argskwd = args, kwd
            return self.CONTINUE

if __name__=='__main__':
    main()