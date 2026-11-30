#!/usr/bin/env python3
# CGL_6_A: Segment Set - Segment Intersections: Manhattan Geometry

from enum import IntEnum




class Action(IntEnum):
    ADD = 1
    SEARCH = 2
    REMOVE = 3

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



    def is_red(self):
        return self.color == Color.RED



    def __str__(self):
        return ('(' + str(self.left) + ', '
                + str(self.value) + ', ' + str(self.right) + ')')

# ... 


    def __init__(self):
        self.value = None
        self.left = None
        self.right = None
        self.color = None
        self.valid = False

# ... 




    def __str__(self):
        return 'Leaf'


Leaf = LeafNode()




class RedBlackBST:

# ... 



        def _add(node):

        # ... 

            node = self._balance(node)
            return node
 

        # ... 







        def _remove(node):
            if node is Leaf:
                return
            if node.value > value:
                _remove(node.left)
            elif node.value < value:
                _remove(node.right)
            else:
                node.valid = False

        _remove(self.root)

# ... 


        def _range(node):

        # ... 

                    count += 1
                return count
 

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