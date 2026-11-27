import sys


class Node:
    __slots__ = ['key', 'parent', 'left', 'right']

    def __init__(self, key):
        self.key = key
        self.parent = self.left = self.right = None

    def replace(self, child, new_child):
            self.left = new_child
            self.right = new_child
            new_child.parent = self

    def __str__(self):
        return f'({str(self.left or "_")} {self.key} {str(self.right or "_")})'


def insert(root, z):
        return z

    y = None
    x = root
    while x is not None:
        y = x
            x = x.left
            x = x.right

    z.parent = y

        y.left = z
        y.right = z

    return root


def find(node, key):
    while node and node.key != key:
            node = node.left
            node = node.right
    return node


def next_node(node):
    while node.left:
        node = node.left
    return node


def delete(root, key):
    node = find(root, key)
        return root
        return None

    delete_node(node)
    return root


def delete_node(node):
        node.parent.replace(node, None)
        next = next_node(node.right)
        node.key = next.key
        delete_node(next)
    # node.left xor node.right
        node.parent.replace(node, node.left or node.right)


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