import math


class SegmentTree:
    __slots__ = ["elem_size", "tree_size", "tree", "lazy"]

    def __init__(self, a: list, default: int):
        real_size = len(a)
        self.elem_size = 1 << math.ceil(math.log2(real_size))
        self.tree_size = 2 * self.elem_size
        self.tree = [default]*self.elem_size + a + [default]*(self.elem_size - real_size)
        self.lazy = [None]*self.tree_size
        self.init_tree()

    def init_tree(self):
        tree = self.tree
        for i in range(self.elem_size-1, 0, -1):
            left, right = tree[i << 1], tree[(i << 1)+1]
            # ===== change me =====
            tree[i] = left if left < right else right

    def get_indexes(self, l: int, r: int):
        '''[x, y)'''
        l, r, indexes = l+self.elem_size, r+self.elem_size, []
        append = indexes.append
        while l < r:
            if l & 1:
                append(l)
                l += 1
            if r & 1:
                r -= 1
                append(r)
            l, r = l >> 1, r >> 1

        return indexes

    def get_indexes_with_propagation(self, l: int, r: int, current_node: int, l_end: int, r_end: int):
        # print(l,r,current_node,l_end,r_end,self.lazy[current_node])
        indexes = []
        tree, lazy = self.tree, self.lazy
        lazy_value = lazy[current_node]
        left_child, right_child = current_node << 1, (current_node << 1) + 1

        if lazy_value is not None:
            self.lazy[current_node] = None
            tree[current_node] = lazy_value
            if left_child < self.tree_size:
                if left_child < self.elem_size:
                    lazy[left_child] = lazy[right_child] = lazy_value
                else:
                    tree[left_child] = tree[right_child] = lazy_value

        if l == l_end and r == r_end:
            return [current_node]

        mid = (l_end + r_end) // 2

        if l < mid:
            l_r = r if r < mid else mid
            indexes += self.get_indexes_with_propagation(l, l_r, left_child, l_end, mid)

        if r > mid:
            r_l = l if mid < l else mid
            indexes += self.get_indexes_with_propagation(r_l, r, right_child, mid, r_end)

        return indexes

    def update_lazy(self, l, r, value):
        indexes = sorted(self.get_indexes_with_propagation(l, r, 1, 0, self.elem_size))
        l = self.elem_size
        lazy, tree = self.lazy, self.tree
        for idx in indexes:
            if idx < self.elem_size:
                lazy[idx] = value
            else:
                tree[idx] = value
        # Update ancestors
        for idx in reversed(indexes):
            if idx < self.elem_size:
                left_child = idx << 1
                right_child = (idx << 1) + 1
                left_val = lazy[left_child] if lazy[left_child] is not None else tree[left_child]
                right_val = lazy[right_child] if lazy[right_child] is not None else tree[right_child]
                tree[idx] = left_val if left_val < right_val else right_val

    def get_value(self, l: int, r: int):
        tree = self.tree
        index_list = self.get_indexes_with_propagation(l, r, 1, 0, self.elem_size)

        # ===== change me =====
        return min(tree[n] for n in index_list)

    def update_tree(self, k: int):
        tree, lazy = self.tree, self.lazy
        if k > self.elem_size:
            k >>= 1

        while k > 1:
            left, right = k << 1, (k << 1)+1
            left_value = lazy[left] or tree[left]
            right_value = lazy[right] or tree[right]
            # ===== change me =====
            tree[k] = left_value if left_value < right_value else right_value

            k >>= 1

    def set_value(self, i: int, value: int, op: str):
        k = self.elem_size + i
        if op == "=":
            self.tree[k] = value
        elif op == "+":
            self.tree[k] += value
        self.update_tree(k)


n, q = map(int, input().split())
rmq = SegmentTree([2**31-1]*n, 2**31-1)
ans = []
for _ in [0]*q:
    l = list(map(int, input().split()))
    if l[0] == 0:
        rmq.update_lazy(l[1], l[2]+1, l[3])
    else:
        ans.append(rmq.get_value(l[1], l[2]+1))

print("\n".join([str(n) for n in ans]))
