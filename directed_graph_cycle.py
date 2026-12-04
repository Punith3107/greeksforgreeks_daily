class Solution:
    def isCyclic(self, adj):
        n=len(adj)
        visited=[0]*n
        def dfs(node):
            visited[node]=1
            for x in adj[node]:
                if visited[x]==1:
                    return True
                if visited[x]==0 and dfs(x):
                    return True
            visited[node]=2
            return False
        for i in range(n):
            if visited[i]==0:
                if dfs(i):
                    return True
        return False
