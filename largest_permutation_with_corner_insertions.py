from collections import deque

class Solution:
    def largestPermutation(self,arr):
        q=deque()
        for x in arr:
            if not q or x>=q[0]:
                q.appendleft(x)
            else:
                q.append(x)
        return list(q)
