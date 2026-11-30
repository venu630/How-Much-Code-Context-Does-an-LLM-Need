#!/usr/bin/env python3
# CGL_6_A: Segment Set - Segment Intersections: Manhattan Geometry

from enum import IntEnum

# ... 



    def flip(c):
        return [Color.RED, Color.BLACK][c.value]




class Node:
    __slots__ = ('value', 'left', 'right', 'color', 'valid')



    def __init__(self, value):
        self.value = value
        self.left = Leaf
        self.right = Leaf
        self.color = Color.RED
        self.valid = True



    def flip_color(self):
        self.color = Color.flip(self.color)

# ... 



    def __str__(self):
        return ('(' + str(self.left) + ', '
                + str(self.value) + ', ' + str(self.right) + ')')

# ... 








class RedBlackBST:

# ... 











        def _range(node):

        # ... 

        return _range(self.root)

# ... 




def count_intersections(segments):
    segments.sort()
    tree = RedBlackBST()
    count = 0
    for seg in segments:
        x, action, y = seg
        if action == Action.SEARCH:
            count += tree.count(*y)
        elif action == Action.ADD:
            tree.add(y)
        elif action == Action.REMOVE:
            tree.remove(y)

    return count




def run():
    n = int(input())
    segs = []

    [MASK]

    print(count_intersections(segs))


if __name__ == '__main__':
    run()