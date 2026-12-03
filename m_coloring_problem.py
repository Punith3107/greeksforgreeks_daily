class Solution:
    def graphColoring(self, adj, m):
        v=len(adj)
        color=[-1]*v
        def solve(node):
            if node==v:
                return True
            for c in range(m):
                valid=True
                for x in adj[node]:
                    if color[x]==c:
                        valid=False
                        break
                if valid:
                    color[node]=c
                    if solve(node+1):
                        return True
                    color[node]=-1
            return False
        return solve(0)
