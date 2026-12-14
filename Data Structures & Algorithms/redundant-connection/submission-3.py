class DSU:
    def __init__(self, n):
        self.parent=list(range(n))
        self.rank=[0]*n

    def find(self,x):
        if self.parent[x]!=x:
            self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        parentA, parentB=self.find(x), self.find(y)
        if parentA==parentB:
            return False
        if self.rank[parentA]>self.rank[parentB]:
            self.parent[parentB]=parentA
        elif self.rank[parentA]<self.rank[parentB]:
            self.parent[parentA]=parentB
        else:
            self.parent[parentB]=parentA
            self.rank[parentA]+=1
        return True
        
        

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n=len(edges)
        dsu=DSU(n)
        redundant_nodes=[]
        for u,v in edges:
            if not dsu.union(u-1,v-1):
                redundant_nodes.append([u,v])
        return redundant_nodes[-1]

        