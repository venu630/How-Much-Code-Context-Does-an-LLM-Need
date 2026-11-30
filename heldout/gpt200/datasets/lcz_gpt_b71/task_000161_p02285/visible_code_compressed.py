import sys




class Node:
    __slots__ = ['key', 'parent', 'left', 'right']

# ... 




 

def insert(root, z):

    # ... 

    z.parent = y
 

    # ... 

    return root

# ... 





def delete(root, key):
    node = find(root, key)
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
        next = next_node(node.right)
        node.key = next.key
        delete_node(next)
    else:  # node.left xor node.right
        node.parent.replace(node, node.left or node.right)

# ... 





def print_tree(root):
    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))


root = None

n = int(sys.stdin.readline())
[MASK]