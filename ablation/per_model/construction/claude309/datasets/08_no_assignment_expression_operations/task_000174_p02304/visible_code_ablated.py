#!/usr/bin/env python3
# CGL_6_A: Segment Set - Segment Intersections: Manhattan Geometry

from enum import IntEnum


class Action(IntEnum):
      
      
      


class Color(IntEnum):
      
      

    @staticmethod
    def flip(c):
        return [Color.RED, Color.BLACK][c.value]


class Node:
          

    def __init__(self, value):
          
          
          
          
          

    def flip_color(self):
          

    def is_red(self):
        return self.color == Color.RED

    def __str__(self):
        return ('(' + str(self.left) + ', '
                + str(self.value) + ', ' + str(self.right) + ')')


class LeafNode(Node):
    def __init__(self):
          
          
          
          
          

    def flip_color(self):
        pass

    def is_red(self):
        return False

    def __str__(self):
        return 'Leaf'


Leaf = LeafNode()


class RedBlackBST:
    def __init__(self):
          

    def add(self, value):
        def _add(node):
            if node is Leaf:
                  
            if node.value > value:
                  
            elif node.value < value:
                  
            else:
                if not node.valid:
                      

              
            return node

          
          

    def _balance(self, node):
        if node.right.is_red() and not node.left.is_red():
              
        if node.left.is_red() and node.left.left.is_red():
              
        if node.left.is_red() and node.right.is_red():
              
        return node

    def _rotate_left(self, node):
          
          
          
          
          
        return x

    def _rotate_right(self, node):
          
          
          
          
          
        return x

    def _flip_colors(self, node):
        node.flip_color()
        node.left.flip_color()
        node.right.flip_color()
        return node

    def remove(self, value):
        def _remove(node):
            if node is Leaf:
                return
            if node.value > value:
                _remove(node.left)
            elif node.value < value:
                _remove(node.right)
            else:
                  

        _remove(self.root)

    def count(self, min_, max_):
        def _range(node):
            if node is Leaf:
                return 0

            if node.value > max_:
                return _range(node.left)
            elif node.value < min_:
                return _range(node.right)
            else:
                    
                if node.valid:
                      
                return count

        return _range(self.root)

    def __str__(self):
        return str(self.root)


def count_intersections(segments):
    segments.sort()
      
      
    for seg in segments:
            
        if action == Action.SEARCH:
              
        elif action == Action.ADD:
            tree.add(y)
        elif action == Action.REMOVE:
            tree.remove(y)

    return count


def run():
      input()
      

    [MASK]

    print(count_intersections(segs))


if __name__ == '__main__':
    run()