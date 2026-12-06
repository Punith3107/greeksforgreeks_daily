class Solution:
    def findAncestors(self, adj):
        V=len(adj)
        ans=[set() for _ in range(V)]
        for u in range(V):
            stack=list(adj[u])
            visited=set()
            while stack:
                node=stack.pop()
                if node not in visited:
                    visited.add(node)
                    ans[node].add(u)
                    stack.extend(adj[node])
        return [sorted(x) for x in ans]
