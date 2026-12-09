import heapq
class Solution:
    def findMinCycle(self, adj):
        V=len(adj)
        edges=[]
        for u in range(V):
            for v,w in adj[u]:
                if u<v:
                    edges.append((u,v,w))
        ans=float('inf')
        for u,v,w in edges:
            dist=[float('inf')]*V
            dist[u]=0
            pq=[(0,u)]
            while pq:
                d,node=heapq.heappop(pq)
                if d!=dist[node]:
                    continue
                if node==v:
                    break
                for x,cost in adj[node]:
                    if (node==u and x==v and cost==w) or (node==v and x==u and cost==w):
                        continue
                    nd=d+cost
                    if nd<dist[x]:
                        dist[x]=nd
                        heapq.heappush(pq,(nd,x))
            if dist[v]!=float('inf'):
                ans=min(ans,dist[v]+w)
        return ans
