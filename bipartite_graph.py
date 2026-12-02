class Solution:
    def isBipartite(self, adj):
        n=len(adj)
        color=[-1]*n
        from collections import deque

        for i in range(n):
            if color[i]==-1:
                q=deque([i])
                color[i]=0

                while q:
                    node=q.popleft()
                    for x in adj[node]:
                        if color[x]==-1:
                            color[x]=1-color[node]
                            q.append(x)
                        elif color[x]==color[node]:
                            return False
        return True
