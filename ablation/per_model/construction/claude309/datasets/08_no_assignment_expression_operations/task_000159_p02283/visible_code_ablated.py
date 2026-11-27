class NullNode():
    def __init__(self):
          

class Node():
    def __init__(self, id):
          
          
          
          

def preorder(node, out_list=[]):
    if node.id is not None:
        out_list.append(str(node.id))
           
           
    return out_list

def inorder(node, out_list=[]):
    if node.id is not None:
           
        out_list.append(str(node.id))
           
    return out_list

def insert(node, root_node):
      
      

    while temp_node.id is not None:
          
        if node.id < temp_node.id:
              
        else:
              

      
    if node.id < temp_node_parent.id:
          
    else:
          

# def find(id,root_node):
#     node = root_node
#     while node.id is not None:
#         if id < node.id:
#             node = node.left
#         elif id > node.id:
#             node = node.right
#         else:
#             print('yes')
#             break
#     else:
#         print('no')
#
# def delete(id, root_node):
#     # 作成中
#     type = ''
#     node = root_node
#     node_parent = NullNode()
#     while node.id != id:
#         node_parent = node
#         if id < node.id:
#             node = node.left
#             type = 'L'
#         else:
#             node = node.right
#             type = 'R'
#     if node.right is not None:
#         node.right.parent = node_parent
#     elif node.left is not None:
#         node.left.parent = node_parent
#     else:
#         node.parent = NullNode()
#
#     if type == 'L':
#         node_parent.left = NullNode()
#     else:
#         node_parent.right = NullNode()

import sys
n = int(input())
input_lines = sys.stdin.readlines()
root_node = NullNode()
for i in range(n):
      
      
    [MASK]