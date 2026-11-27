#!/usr/bin/python3

from fractions import Fraction
import os
import sys


    M = read_int()
    A = [Vec(*read_ints()) for _ in range(M)]
    print(solve(M, A))


    D = [[None] * M for _ in range(M)]
    last_did = 0
    did_map = {}
    for i in range(M):
        [MASK]

    used = [False] * M
    m = {}
    best = 0

        nonlocal best
        while i < M and used[i]:
            i += 1
        if i == M:
            s = 0
            for c in m.values():
                s += c * (c - 1) // 2
            best = max(best, s)
            return

        used[i] = True
        for j in range(i + 1, M):
            if used[j]:
                continue
            used[j] = True
            d = D[i][j]
            if d not in m:
                m[d] = 1
            else:
                m[d] += 1
            rec(i + 1)
            m[d] -= 1
            if m[d] == 0:
                del m[d]
            used[j] = False
        used[i] = False

    rec(0)
    return best


###############################################################################

        self.x = x
        self.y = y
        super().__init__()

        return Vec(self.x + other.x, self.y + other.y)

        return Vec(self.x - other.x, self.y - other.y)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x / scalar, self.y / scalar)

        self.x += other.x
        self.y += other.y
        return self

        self.x -= other.x
        self.y -= other.y
        return self

        self.x *= scalar
        self.y *= scalar
        return self

        self.x /= scalar
        self.y /= scalar
        return self

        return Vec(-self.x, -self.y)

        return self.x == other.x and self.y == other.y

        return not self.__eq__(other)

        return hash(('Vec', self.x, self.y))

        return self.x * other.x + self.y * other.y

        return self.x * other.y - self.y * other.x

        return self.x * self.x + self.y * self.y

        return math.sqrt(float(self.abs2()))

        return '({}, {})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ


    return sys.stdin.readline().rstrip()


    return int(inp())


    return [int(e) for e in inp().split()]


    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()