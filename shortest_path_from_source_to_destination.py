import heapq

class Solution:
    def shortestPath(self,adj,src,dest):
        n=len(adj)
        dist=[float('inf')]*(n+1)
        dist[dest]=0
        pq=[(0,dest)]

        while pq:
            d,u=heapq.heappop(pq)

            if d!=dist[u]:
                continue

            for v,w in adj[u-1]:
                nd=d+w
                if nd<dist[v]:
                    dist[v]=nd
                    heapq.heappush(pq,(nd,v))

        if dist[src]==float('inf'):
            return [-1]

        path=[src]
        u=src

        while u!=dest:
            for v,w in sorted(adj[u-1]):
                if dist[u]==w+dist[v]:
                    path.append(v)
                    u=v
                    break

        return path
