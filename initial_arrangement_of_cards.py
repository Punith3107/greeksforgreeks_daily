from collections import deque

class Solution:
    def rotation(self, n):
        q = deque()

        for i in range(n, 0, -1):
            q.appendleft(i)
            q.rotate(i)

        return list(q)
