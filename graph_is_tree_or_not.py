class Solution:
    def isTree(self,V,edges):
        parent=list(range(V))
        size=[1]*V

        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x

        for u,v in edges:
            a=find(u)
            b=find(v)

            if a==b:
                return False

            if size[a]<size[b]:
                a,b=b,a

            parent[b]=a
            size[a]+=size[b]

        return len(edges)==V-1
