from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Step 3: Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological sort function
        def topoSort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == size:
                return result

            return []

        # Step 5: Sort groups
        sortedGroups = topoSort(
            groupGraph, groupIndegree, m
        )

        if not sortedGroups:
            return []

        # Step 6: Sort items
        sortedItems = topoSort(
            itemGraph, itemIndegree, n
        )

        if not sortedItems:
            return []

        # Step 7: Group items according to sorted order
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Step 8: Build final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer