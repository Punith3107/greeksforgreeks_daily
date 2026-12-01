class Solution:
    def isCycle(self, adj):
        n=len(adj)
        visited=[False]*n

        def dfs(node,parent):
            visited[node]=True
            for x in adj[node]:
                if not visited[x]:
                    if dfs(x,node):
                        return True
                elif x!=parent:
                    return True
            return False

        for i in range(n):
            if not visited[i]:
                if dfs(i,-1):
                    return True
        return False
