import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


class Treap:
    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

    def __init__(self):
        self.root = None

    def insert(self, key, priority):
        def _insert(node):
                return Node(key, priority, None, None)
                node = node._replace(left=_insert(node.left))
                    node = self._rotate_right(node)
                node = node._replace(right=_insert(node.right))
                    node = self._rotate_left(node)
            # node.key == key
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _insert(self.root)

    def delete(self, key):
        def _delete(node):
                return None
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

        self.root = _delete(self.root)

    def find(self, key):
        def _find(node):
                return False
                return _find(node.left)
                return _find(node.right)
                return True

        return _find(self.root)

    def inorder(self):
        def _inorder(node):
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
        return _inorder(self.root)

    def preorder(self):
        def _preorder(node):
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
        return _preorder(self.root)

    def postorder(self):
        def _postorder(node):
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
        return _postorder(self.root)

    def _rotate_left(self, node):
        assert node.right is not None
        top = node.right
        node = node._replace(right=top.left)
        top = top._replace(left=node)
        return top

    def _rotate_right(self, node):
        assert node.left is not None
        top = node.left
        node = node._replace(left=top.right)
        top = top._replace(right=node)
        return top

    def _heap_invariant(self, node):
            return True
        key, priority, left, right = node
        return ((left is None or priority > left.priority)
                and (right is None or priority > right.priority))

    def _bst_invariant(self, node):
            return True
        key, priority, left, right = node
        return ((left is None or key > left.key)
                and (right is None or key < right.key))

    def __str__(self):
        def _str(node):
                return ''
                k, p, l, r = node
                return '({}[{}/{}]{})'.format(_str(l), k, p, _str(r))
        return _str(self.root)


def run():
    input()
    tree = Treap()

    for line in sys.stdin:
            key, priority = [int(i) for i in line[7:].split()]
            tree.insert(key, priority)
                print("yes")
                print("no")
            tree.delete(int(line[7:]))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
            raise ValueError('invalid command')
        # print(tree)


    run()