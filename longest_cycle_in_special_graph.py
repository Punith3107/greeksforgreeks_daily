class Solution:
    def longestCycle(self, adj):
        n=len(adj)
        visited=[False]*n
        ans=-1
        for i in range(n):
            if visited[i]:
                continue
            path={}
            node=i
            step=0
            while node not in path and not visited[node]:
                path[node]=step
                visited[node]=True
                step+=1
                if not adj[node]:
                    node=-1
                    break
                node=adj[node][0]
            if node in path:
                ans=max(ans,step-path[node])
        return ans
