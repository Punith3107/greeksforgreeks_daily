from collections import deque
class Solution:
    def minHeightRoot(self, adj):
        n=len(adj)
        if n<=2:
            return list(range(n))
        degree=[len(x) for x in adj]
        q=deque(i for i in range(n) if degree[i]==1)
        remaining=n
        while remaining>2:
            size=len(q)
            remaining-=size
            for _ in range(size):
                u=q.popleft()
                for v in adj[u]:
                    degree[v]-=1
                    if degree[v]==1:
                        q.append(v)
        return list(q)
