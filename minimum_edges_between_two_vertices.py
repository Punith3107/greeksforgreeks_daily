class Solution:
    def minEdges(self, adj, u, v):
        visited=[False]*len(adj)
        q=[(u,0)]
        visited[u]=True
        i=0
        while i<len(q):
            node,dist=q[i]
            i+=1
            if node==v:
                return dist
            for x in adj[node]:
                if not visited[x]:
                    visited[x]=True
                    q.append((x,dist+1))
        return -1
