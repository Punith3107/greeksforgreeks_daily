class Solution:
    def checkPath(self, adj, src, dest):
        visited=[False]*len(adj)
        q=[src]
        visited[src]=True
        while q:
            node=q.pop(0)
            if node==dest:
                return True
            for x in adj[node]:
                if not visited[x]:
                    visited[x]=True
                    q.append(x)
        return False
