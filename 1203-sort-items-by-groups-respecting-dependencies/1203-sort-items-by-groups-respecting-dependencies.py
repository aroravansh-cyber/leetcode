
from collections import deque
class Solution:
    def sortItems(self,n,m,group,beforeItems):
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        itemGraph=[[] for _ in range(n)]
        groupGraph=[[] for _ in range(m)]
        itemDegree=[0]*n
        groupDegree=[0]*m
        for i in range(n):
            for j in beforeItems[i]:
                if group[i]==group[j]:
                    itemGraph[j].append(i)
                    itemDegree[i]+=1
                else:
                    groupGraph[group[j]].append(group[i])
                    groupDegree[group[i]]+=1
        def topo(graph,degree):
            queue=deque(i for i in range(len(degree)) if degree[i]==0)
            result=[]
            while queue:
                node=queue.popleft()
                result.append(node)
                for nextNode in graph[node]:
                    degree[nextNode]-=1
                    if degree[nextNode]==0:
                        queue.append(nextNode)
            return result if len(result)==len(degree) else []
        groupOrder=topo(groupGraph,groupDegree)
        itemOrder=topo(itemGraph,itemDegree)
        if not groupOrder or not itemOrder:
            return []
        groupedItems=[[] for _ in range(m)]
        for item in itemOrder:
            groupedItems[group[item]].append(item)
        return [item for groupId in groupOrder for item in groupedItems[groupId]]
