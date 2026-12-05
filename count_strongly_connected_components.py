class Solution:
    def countSCC(self, adj):
        V=len(adj)
        visited=[False]*V
        order=[]
        for i in range(V):
            if not visited[i]:
                stack=[(i,0)]
                visited[i]=True
                while stack:
                    node,j=stack[-1]
                    if j<len(adj[node]):
                        x=adj[node][j]
                        stack[-1]=(node,j+1)
                        if not visited[x]:
                            visited[x]=True
                            stack.append((x,0))
                    else:
                        order.append(node)
                        stack.pop()
        rev=[[] for _ in range(V)]
        for u in range(V):
            for v in adj[u]:
                rev[v].append(u)
        visited=[False]*V
        count=0
        for i in reversed(order):
            if not visited[i]:
                count+=1
                stack=[i]
                visited[i]=True
                while stack:
                    node=stack.pop()
                    for x in rev[node]:
                        if not visited[x]:
                            visited[x]=True
                            stack.append(x)
        return count
