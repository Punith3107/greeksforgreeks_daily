class Solution:
    def isEulerCircuit(self, adj):
        n=len(adj)
        visited=[False]*n
        start=-1
        for i in range(n):
            if adj[i]:
                start=i
                break
        if start==-1:
            return 2
        stack=[start]
        visited[start]=True
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if not visited[v]:
                    visited[v]=True
                    stack.append(v)
        odd=0
        for i in range(n):
            if adj[i] and not visited[i]:
                return 0
            if len(adj[i])%2:
                odd+=1
        if odd==0:
            return 2
        if odd==2:
            return 1
        return 0
