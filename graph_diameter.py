from collections import deque
class Solution:
    def diameter(self, adj):
        def bfs(start):
            dist=[-1]*len(adj)
            q=deque([start])
            dist[start]=0
            far=start
            while q:
                u=q.popleft()
                if dist[u]>dist[far]:
                    far=u
                for v in adj[u]:
                    if dist[v]==-1:
                        dist[v]=dist[u]+1
                        q.append(v)
            return far,dist[far]
        far,_=bfs(0)
        _,ans=bfs(far)
        return ans
