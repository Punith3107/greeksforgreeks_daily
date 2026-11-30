class Solution:
    def countPaths(self, adj, u, v):
        MOD=10**9+7
        memo={}
        def dfs(node):
            if node==v:
                return 1
            if node in memo:
                return memo[node]
            total=0
            for x in adj[node]:
                total=(total+dfs(x))%MOD
            memo[node]=total
            return total
        return dfs(u)
