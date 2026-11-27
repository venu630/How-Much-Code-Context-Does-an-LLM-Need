from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
import math
import bisect
import random
from itertools import permutations, accumulate, combinations, product
import sys
import string
from bisect import bisect_left, bisect_right
from math import factorial, ceil, floor
from operator import mul
from functools import reduce
from pprint import pprint
sys.setrecursionlimit(2147483647)


INF = float('inf')
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return sys.stdin.readline().strip()
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
def SRL(n): return [list(S()) for i in range(n)]
def MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]
mod = 1000000007



from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
import math
import bisect
import random
from itertools import permutations, accumulate, combinations, product
import sys
import string
from bisect import bisect_left, bisect_right
from math import factorial, ceil, floor
from operator import mul
from functools import reduce


INF = float('inf')
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return sys.stdin.readline().strip()
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
def SRL(n): return [list(S()) for i in range(n)]
def MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]
mod = 1000000007


n, mod = LI()

def mod_combination(n, r, mod=mod):
    if r > n:
        return 0
    fact = 1
    for i in range(n - r + 1, n + 1):
        fact = fact * i % mod
    divisor = 1
    for j in range(1, r + 1):
        divisor = divisor * j % mod
    return fact * pow(divisor, mod - 2, mod) % mod



sterling_number = [[0] * (n + 2) for _ in range(n + 2)]
for i in range(1, n + 2):
    sterling_number[i][1] = 1
# n個の区別できるものをk個の(n個以下)の区別不可能なグループに分けることに(i, j)が対応
# n >= k
for i in range(1, n + 2):
    for j in range(2, i + 1):
        sterling_number[i][j] = (j * sterling_number[i - 1][j] % mod + sterling_number[i - 1][j - 1]) % mod




factorial_list = [1] * (n + 1)
fact = 1
for i in range(1, n + 1):
    fact = fact * i % mod
    factorial_list[i] = fact




n_combination_list = [1] * (n + 1)
for i in range(1, n + 1):
    n_combination_list[i] = factorial_list[n] * pow(factorial_list[n - i], mod - 2, mod) % mod * pow(factorial_list[i], mod - 2, mod) % mod



ans = pow(2, pow(2, n, mod), mod)


Looking at this problem, I need to find the number of sets of ramen bowls (subsets of the $2^N$ possible topping combinations) such that:
1. No duplicate topping sets (so we're choosing a subset of the $2^N$ possible ramen types)
2. Each topping appears in at least 2 bowls

Let me analyze the problem mathematically:

- There are $2^N$ possible ramen types (each corresponds to a subset of the N toppings)
- We need to choose a collection S of these types such that each topping appears in at least 2 types in S

This is equivalent to counting the number of subsets S ⊆ P({1,...,N}) (where P is power set) such that for each element i ∈ {1,...,N}, the number of sets in S that contain i is ≥ 2.

Let me think in terms of indicator vectors. Each ramen type can be represented as a vector in {0,1}^N. We need to choose a set of vectors such that for each coordinate j, the sum of the j-th coordinates across all chosen vectors is ≥ 2.

This is a classic inclusion-exclusion problem. Let's define:

- Total number of subsets of the $2^N$ ramen types: $2^{2^N}$
- But we need to exclude subsets where at least one topping appears in 0 or 1 bowls.

Let A_i be the set of subsets where topping i appears in fewer than 2 bowls (i.e., 0 or 1 times).

We want |∩_i A_i^c| = total - |∪_i A_i|

By inclusion-exclusion:
$$|\bigcap_{i=1}^N A_i^c| = \sum_{k=0}^N (-1)^k \binom{N}{k} f(k)$$

where f(k) is the number of subsets where k specific toppings (say toppings 1..k) each appear in fewer than 2 bowls.

For k specific toppings, each of these toppings can appear 0 or 1 times. For the remaining N-k toppings, there's no restriction.

Let's think about how to count f(k). For the k restricted toppings, each ramen type is determined by which of the N-k unrestricted toppings it has, plus which subset of the k restricted toppings it has.

But the constraint is that each of the k restricted toppings appears in at most 1 ramen bowl in our collection.

This means: for each restricted topping i (1 ≤ i ≤ k), we can have at most one ramen bowl that contains topping i.

So the structure is:
- We can choose any subset of ramen types that don't contain any of the k restricted toppings (these are determined solely by the N-k unrestricted toppings) - there are $2^{2^{N-k}}$ such subsets.
- Additionally, for each restricted topping i, we can choose at most one ramen type that contains i (and any combination of the other N-1 toppings).

Actually, let me reconsider. A better approach is to think in terms of the characteristic function.

Each ramen type corresponds to a subset S ⊆ [N]. We want to choose a collection C of subsets such that for each element i ∈ [N], |{S ∈ C : i ∈ S}| ≥ 2.

This is equivalent to: for each i, the i-th coordinate of the sum (over C) of indicator vectors is ≥ 2.

Using inclusion-exclusion on the condition "element i appears in fewer than 2 sets":

Let g(k) be the number of collections where k specific elements each appear in at most 1 set.

For k specific elements, say {1,2,...,k}, each of these elements can appear in 0 or 1 sets in our collection.

Consider the structure: any set in our collection can be written as T ∪ U where T ⊆ {k+1,...,N} and U ⊆ {1,...,k}.

The constraint is that for each i ∈ {1,...,k}, at most one set in our collection has i ∈ U.

This means: for each non-empty subset U ⊆ {1,...,k}, we can include at most one set of the form T ∪ U for each fixed T? No, that's not right.

Actually, for each element i ∈ {1,...,k}, we can have at most one set in our collection that contains i. So if we have two different sets that both contain i, that's invalid.

This means: for each i ∈ {1,...,k}, the sets that contain i must be a subset of size at most 1.

So the collection C can be partitioned into:
- C_0: sets that contain none of {1,...,k} (i.e., subsets of {k+1,...,N})
- For each i ∈ {1,...,k}: possibly one set that contains i (and may contain other elements from {1,...,k} as well, but if it contains multiple restricted elements, it counts toward all of them)

Wait, this is getting complicated. Let me think differently.

For k specific elements that must each appear in at most 1 set, consider that each set in our collection is determined by which of the N-k unrestricted elements it contains, and which subset of the k restricted elements it contains.

The constraint is: for each restricted element i, at most one set in our collection contains i.

This means: if we look at the projection onto the restricted elements, we have a collection of subsets of [k] such that each element appears in at most one subset. This is equivalent to a matching where each element is in at most one subset - but since subsets can have multiple elements, this means the subsets must be pairwise disjoint.

Actually, no: if element 1 appears in set A and element 2 appears in set B, that's fine as long as A ≠ B. The constraint is only per element, not per pair.

So for the restricted elements, we can have multiple sets, as long as no element appears in more than one set. This means the sets, when restricted to the k elements, must be pairwise disjoint.

So the structure is:
- Choose any collection of subsets of the unrestricted elements {k+1,...,N} (there are $2^{2^{N-k}}$ ways)
- For the restricted elements {1,...,k}, choose a collection of pairwise disjoint subsets (including possibly the empty set multiple times? No, because if we have two identical subsets of the restricted elements, then each element in that subset would appear in two sets, violating the constraint).

Actually, for the restricted part, we can have at most one set containing any given element. So for each element i ∈ {1,...,k}, we can choose:
- No set contains i, or
- Exactly one set contains i

But if one set contains i and another set contains j, that's fine as long as i ≠ j.

The key insight: the collection of subsets of {1,...,k} that we choose must be such that no element appears in more than one subset. This means the subsets are pairwise disjoint.

How many collections of pairwise disjoint subsets of [k] are there?

For each element i ∈ [k], we decide which set (if any) contains it. If we have m sets total, then each element chooses which of the m sets it belongs to, or none.

But the sets are unlabeled in our collection (since we're counting sets of ramen, not ordered tuples).

Wait, no - in our problem, the collection is a set (unordered), but the ramen types are distinct by their topping combinations.

Let me reconsider the counting of f(k): the number of subsets C of P([N]) such that for each i ∈ [k], |{S ∈ C : i ∈ S}| ≤ 1.

For each subset T ⊆ [N], let x_T ∈ {0,1} indicate whether T is in C.

The constraint is: for each i ∈ [k], ∑_{T: i∈T} x_T ≤ 1.

This is a system of linear constraints.

The number of solutions is the number of 0-1 vectors (x_T) satisfying these constraints.

Note that the variables x_T for T that contain different restricted elements are linked by the constraints.

Actually, let's group the subsets by their intersection with the unrestricted part.

For each U ⊆ {k+1,...,N}, consider all subsets of the form V ∪ U where V ⊆ {1,...,k}. There are 2^k such subsets for each U.

The constraint is that for each i ∈ {1,...,k}, at most one of the subsets V ∪ U where i ∈ V can be selected.

For a fixed U, the constraints on the subsets V ∪ U (V ⊆ {1,...,k}) are: for each i ∈ {1,...,k}, at most one V containing i can be selected.

This means for each U, the collection of V's we select must be pairwise disjoint subsets of {1,...,k}.

How many collections of pairwise disjoint subsets of [k] are there?

For each element i ∈ [k], we decide which selected subset (if any) contains i. If we select m subsets, then each element chooses which of the m subsets it belongs to, or none.

But the subsets are unlabeled, so this is tricky.

Actually, for each element i, we can decide:
- i is in no selected subset, or
- i is in exactly one selected subset

The selected subsets are determined by which elements are grouped together.

This is equivalent to: for each element i, we assign it to a "label" j ∈



print(ans)
