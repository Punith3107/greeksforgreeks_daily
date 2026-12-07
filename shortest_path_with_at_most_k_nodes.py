class Solution:
    def findCheapestCost(self, V, edges, src, dst, k):
        inf=float('inf')
        dist=[inf]*V
        dist[src]=0
        for _ in range(k+1):
            temp=dist[:]
            for u,v,w in edges:
                if dist[u]!=inf:
                    temp[v]=min(temp[v],dist[u]+w)
            dist=temp
        return -1 if dist[dst]==inf else dist[dst]
