from collections import deque


def topo_sort(V, edges):
    adj = [[] for _ in range(V)]
    indeg = [0]*V
    for u,v in edges:
        adj[u].append(v)
        indeg[v]+=1

    order=[]
    for _ in range(V):
        if 0 not in indeg: return []   # cycle check
        u = indeg.index(0)            # pick first indegree 0
        order.append(u)
        indeg[u] = -1                 # mark visited
        for v in adj[u]: indeg[v]-=1
    return order

# Example
V=6
edges=[(5,2),(5,0),(4,0),(4,1),(2,3),(3,1)]
print("Topological Order:", topo_sort(V,edges))
