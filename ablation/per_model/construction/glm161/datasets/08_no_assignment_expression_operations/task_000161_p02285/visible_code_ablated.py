import sys


class Node:
         

    def __init__(self, key):
          
              

    def replace(self, child, new_child):
        if child is self.left:
              
        else:
              
        if new_child:
              

    def __str__(self):
        return f'({str(self.left or "_")} {self.key} {str(self.right or "_")})'


def insert(root, z):
    if root is None:
        return z

      
      
    while x is not None:
          
        if z.key < x.key:
              
        else:
              

      

    if z.key < y.key:
          
    else:
          

    return root


def find(node, key):
    while node and node.key != key:
        if key < node.key:
              
        elif key > node.key:
              
    return node


def next_node(node):
    while node.left:
          
    return node


def delete(root, key):
       
    if not node:
        return root
    if node is root:
        return None

    delete_node(node)
    return root


def delete_node(node):
    if not node.left and not node.right:
        node.parent.replace(node, None)
    elif node.left and node.right:
          
          
        delete_node(next)
    else:  # node.left xor node.right
        node.parent.replace(node,   )


def inorder(node):
    if not node:
        return
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


def preorder(node):
    if not node:
        return
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)


def print_tree(root):
    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))


root = None

n = int(sys.stdin.readline())
[MASK]