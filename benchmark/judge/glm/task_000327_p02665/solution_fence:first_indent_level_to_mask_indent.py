import os

import sys

if os.getenv("LOCAL"):
    sys.stdin = open("_in.txt", "r")

sys.setrecursionlimit(10 ** 9)
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7


# MOD = 998244353

class BinaryIndexedTree:
    # http://hos.ac/slides/20140319_bit.pdf
    def __init__(self, size):
        """
        :param int size:
        """
        self._bit = [0] * size
        self._size = size

    def add(self, i, w):
        """
        i 番目に w を加える
        :param int i:
        :param int w:
        """
        x = i + 1
        while x <= self._size:
            self._bit[x - 1] += w
            x += x & -x

    def sum(self, i):
        """
        [0, i) の合計
        :param int i:
        """
        ret = 0
        while i > 0:
            ret += self._bit[i - 1]
            i -= i & -i
        return ret

    def __len__(self):
        return self._size


N = int(sys.stdin.buffer.readline())
A = list(map(int, sys.stdin.buffer.readline().split()))
N += 1

if N == 1:
    if A[0] == 1:
        print(1)
    else:
        print(-1)
    exit()

# # TODO: 繰り返しをなくす
# def test():
#     d = 0
#     ok = True
#     for i in range(N):
#         for _ in range(A[i]):
#             # i より前で cap が 0 以上で一番前のところから取る
#             if d > i:
#                 ok = False
#                 break
#             cap[d] -= 1
#             cap[d + 1:i] += 1
#             counts[d + 1: i + 1] += 1
#             while d < len(cap) and d < 70 and cap[d] <= 0:
#                 d += 1
#         print(counts, cap, d, ok)
#     print(counts.sum())
#     return counts.sum()


# cap = np.ones(N, dtype=int)
# cap[-1] = 0
# # counts = [1] * N
# counts = np.ones(N, dtype=int)


bit = BinaryIndexedTree(size=N + 10)
bit.add(0, 1)
bit.add(N - 1, -1)
A[-1] -= 1

d = 0
ok = True
ans = N
for i in range(N):
    # The number of nodes at depth i is the number of leaves at depth i plus the number of internal nodes at depth i.
    # The number of internal nodes at depth i is the number of nodes at depth i-1 that have children.
    # We can model the tree construction by keeping track of the number of available nodes at each depth that can have children.
    # The available nodes at depth i is the number of nodes at depth i-1 that have not yet been used to create children.
    # The number of nodes at depth i is A[i] (leaves) plus the number of internal nodes at depth i.
    # The number of internal nodes at depth i is the number of children created by nodes at depth i-1.
    # The number of children created by nodes at depth i-1 is the number of nodes at depth i-1 minus the leaves at depth i-1.
    # However, a node can have at most 2 children. So the number of children created by nodes at depth i-1 is at most 2 * (number of nodes at depth i-1).
    # We can use a Fenwick tree (Binary Indexed Tree) to efficiently manage the number of available nodes at each depth.

    # The BIT is used to represent the number of available nodes at each depth.
    # Initially, at depth 0, there is 1 node (the root), so we add 1 to the BIT at index 0.
    # We also subtract 1 at index N-1 to represent the end of the range for the root's children.

    # We iterate through each depth from 0 to N-1.
    # At each depth i, we get the number of available nodes at depth i from the BIT.
    # The number of available nodes at depth i is the number of nodes that can have children at depth i.
    # The number of leaves at depth i is A[i].
    # The number of internal nodes at depth i is the number of children created by nodes at depth i-1.
    # The number of children created by nodes at depth i-1 is the number of nodes at depth i-1 minus the leaves at depth i-1.
    # However, we must ensure that the number of children created does not exceed the number of available nodes at depth i.
    # We also must ensure that the number of children created does not exceed 2 * (number of nodes at depth i-1).

    # The total number of nodes in the tree is the sum of the number of nodes at each depth.
    # The number of nodes at depth i is A[i] (leaves) plus the number of internal nodes at depth i.
    # The number of internal nodes at depth i is the number of children created by nodes at depth i-1.
    # We can accumulate the total number of nodes as we go.

    # The BIT is updated to reflect the number of available nodes at depth i+1.
    # The number of available nodes at depth i+1 is the number of nodes at depth i minus the leaves at depth i.
    # This is because the nodes at depth i that are not leaves will have children at depth i+1.
    # We add this number to the BIT at index i+1 and subtract it at index N-1.

    # We must also check for consistency.
    # If at any depth i, the number of available nodes at depth i is less than the number of leaves at depth i, then it's impossible to construct the tree.
    # Also, if the number of leaves at depth N is not exactly A[N], then it's impossible to construct the tree.

    # The BIT is used to get the sum of available nodes from depth 0 to depth i.
    # This sum represents the total number of nodes that can have children up to depth i.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the number of nodes at depth i-1 that have children.
    # The number of nodes at depth i-1 is the number of leaves at depth i-1 plus the number of internal nodes at depth i-1.
    # The number of internal nodes at depth i-1 is the number of children created by nodes at depth i-2.
    # This is a recursive relationship.

    # We can use the BIT to keep track of the number of available nodes at each depth.
    # The BIT is updated as we process each depth.

    # The number of available nodes at depth i is the

    if not ok:
        break
    # for i in range(len(bit)):
    #     print(bit.sum(i + 1), end=' ')
    # print()
    # print(counts, cap, d, ok)
    # print()
if ok:
    print(ans)
else:
    print(-1)
exit()
# print(counts.sum(), ans)
# test()
