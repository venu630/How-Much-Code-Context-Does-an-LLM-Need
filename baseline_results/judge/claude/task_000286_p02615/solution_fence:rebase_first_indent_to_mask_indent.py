import os
import sys
from io import BytesIO, IOBase
# from collections import defaultdict as dd
# from collections import deque as dq
# import itertools as it
# from math import sqrt, log, log2
# from fractions import Fraction
import heapq
def main():
    n = int(input())
    nums = list(map(int, input().split()))

    if n<=3:
        nums.sort()
        print(sum(nums[1:]))
        exit()
    

    nums.sort(reverse=True)
    hp = list()
    ans = 0
    heapq.heappush(hp, (-nums[2], nums[1]))
    heapq.heappush(hp, (-nums[3], nums[2]))
    heapq.heappush(hp, (-nums[3], nums[1]))
    ans = sum(nums[:2])

    i = 3
    Let me analyze the problem and the existing code.

    The key insight: Sort players in descending order. The first player gets 0 comfort. The second player gets min of their neighbors when cutting in - but with only 2 players in a circle, they're adjacent to each other on both sides, so comfort = A[0] (the first player's friendliness). Wait, let me re-read.

    Actually, `ans = sum(nums[:2])` suggests the first two players contribute nums[0] + nums[1]. Let me think again.

    - Player 1 (largest): 0 comfort
    - Player 2 (second largest): cuts into circle of 1, gets min(A[0], A[0]) = A[0] = nums[0]... but ans starts as nums[0]+nums[1]?

    Wait, `ans = sum(nums[:2])` = nums[0] + nums[1]. So player 2 gets nums[1]? That doesn't make sense directly.

    Let me reconsider. With sorted descending: nums[0] >= nums[1] >= nums[2] >= ...

    Player arriving 1st: 0 comfort
    Player arriving 2nd: comfort = nums[0] (adjacent to first on both sides, min = nums[0])...

    Hmm, `ans = sum(nums[:2])` = nums[0]+nums[1]. So first two players contribute nums[0]+nums[1]? That means player 2 gets nums[0] comfort, and... player 1 gets nums[1]? That seems odd.

    Actually maybe: first player = nums[1], second player = nums[0], second gets min(nums[1], nums[1]) = nums[1]. Total = nums[1]. But ans = nums[0]+nums[1].

    Let me just trust the code structure. The heap stores (-comfort_gain, neighbor_value) for future players. When player i arrives, they pick the best spot from the heap.

    For player at index i (0-based), they get comfort = top of heap's comfort value. Then they add new heap entries for future players.

    The loop should process players from index 3 onwards (i starts at 3, but we need to handle i=3 which is the 4th player, 0-indexed):

    while i < n:
        val, neighbor = heapq.heappop(hp)
        ans += -val
        # new player nums[i] inserted between two players
        # future players can be adjacent to nums[i] with neighbor nums[i]
        # or adjacent to the other side
        heapq.heappush(hp, (-nums[i], neighbor))
        heapq.heappush(hp, (-nums[i], nums[i-1]))  # not quite right
        i += 1

    Actually, when a new player cuts in between two players with friendliness `neighbor` and some other value, the new player gets `min(neighbor, other)`. Future players cutting next to the new player get `min(nums[i], adjacent)`.

    The heap entry (-comfort, my_friendliness) where comfort is what the next player gets by cutting next to me. When player cuts next to someone with friendliness f, they get min(f, other_neighbor). The heap stores the best possible comfort = -val (which is the friendliness of the better neighbor).

    When we pop (-val, neighbor), the new player gets `val` comfort. Then this new player (nums[i]) becomes a neighbor for future players, so we push (-nums[i], neighbor) meaning future player next to nums[i] gets min(nums[i], neighbor).

    while i < n:
        val, neighbor = heapq.heappop(hp)
        ans += -val
        heapq.heappush(hp, (-nums[i], neighbor))
        heapq.heappush(hp, (-nums[i], -val))
        i += 1

    Wait, neighbor here is the friendliness of the other neighbor. So new entries: (-min(nums[i], neighbor), ...) and (-min(nums[i], -val), ...).

    Actually simpler - just push (-nums[i], ...) since nums[i] <= previous values:

    while i < n:
        val, neighbor = heapq.heappop(hp)
        ans += -val
        heapq.heappush(hp, (-nums[i], neighbor))
        heapq.heappush(hp, (-(-val), nums[i]))
        i += 1

    The replacement code:

    while i < n:
        val, neighbor = heapq.heappop(hp)
        ans += -val
        heapq.heappush(hp, (-nums[i], neighbor))
        heapq.heappush(hp, (-(-val), nums[i]))
        i += 1
    print(ans)






































# region fastio
BUFSIZE = 8192
class FastIO(IOBase):
    newlines = 0
    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None
 
    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()
 
    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()
 
    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)

class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
# endregion
 
if __name__ == "__main__":
    main()
