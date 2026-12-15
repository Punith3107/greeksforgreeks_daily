from collections import deque

class Solution:
    def nodeLevel(self, adj, x):
        V=len(adj)
        dist=[-1]*V
        q=deque([0])
        dist[0]=0
        while q:
            u=q.popleft()
            if u==x:
                return dist[u]
            for v in adj[u]:
                if dist[v]==-1:
                    dist[v]=dist[u]+1
                    q.append(v)
        return -1
