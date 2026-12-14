class Solution:
    def reachableRooms(self, n, gates):
        adj=[[] for _ in range(n)]
        rev=[[] for _ in range(n)]
        for u,v in gates:
            u-=1
            v-=1
            adj[u].append(v)
            rev[v].append(u)
        visited=[False]*n
        order=[]
        for i in range(n):
            if not visited[i]:
                stack=[(i,0)]
                visited[i]=True
                while stack:
                    u,j=stack[-1]
                    if j<len(adj[u]):
                        v=adj[u][j]
                        stack[-1]=(u,j+1)
                        if not visited[v]:
                            visited[v]=True
                            stack.append((v,0))
                    else:
                        order.append(u)
                        stack.pop()
        comp=[-1]*n
        sizes=[]
        for u in reversed(order):
            if comp[u]==-1:
                cid=len(sizes)
                size=0
                stack=[u]
                comp[u]=cid
                while stack:
                    x=stack.pop()
                    size+=1
                    for v in rev[x]:
                        if comp[v]==-1:
                            comp[v]=cid
                            stack.append(v)
                sizes.append(size)
        out=[False]*len(sizes)
        for u in range(n):
            for v in adj[u]:
                if comp[u]!=comp[v]:
                    out[comp[u]]=True
        sinks=[i for i in range(len(sizes)) if not out[i]]
        return sizes[sinks[0]] if len(sinks)==1 else 0
