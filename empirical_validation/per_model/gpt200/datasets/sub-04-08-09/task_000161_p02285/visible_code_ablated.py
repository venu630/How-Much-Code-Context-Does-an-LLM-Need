import sys


class Node:
         

    def __init__(self, key):
          
              

    def replace(self, child, new_child):
              
              
              

    def __str__(self):
        return f'({str(self.left or "_")} {self.key} {str(self.right or "_")})'


def insert(root, z):
        return z

      
      
    while x is not None:
          
              
              

      

          
          

    return root


def find(node, key):
    while node and node.key != key:
              
              
    return node


def next_node(node):
    while node.left:
          
    return node


def delete(root, key):
       
        return root
        return None

    delete_node(node)
    return root


def delete_node(node):
        node.parent.replace(node, None)
          
          
        delete_node(next)
    
        node.parent.replace(node,   )


def inorder(node):
        return
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


def preorder(node):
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