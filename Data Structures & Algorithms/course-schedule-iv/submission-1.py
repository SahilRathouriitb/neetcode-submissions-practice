class Solution:

    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        graph = dict()

        if len(prerequisites) == 0:
            return [False]*len(queries)

        for i in prerequisites:
            if i[0] not in graph:
                graph[i[0]] = [i[1]]
            else:
                graph[i[0]].append(i[1])

            if i[1] not in graph:
                graph[i[1]] = []

        output = []
        for k in queries:
            tracker = set()
            val = self.dfs(k[0],k[1], graph, tracker)
            output.append(val)

        return output

    def dfs(self, node, match_node, graph, tracker):

        if node == match_node:
            return True

        for j in graph[node]:

            if j in tracker:
                continue
            tracker.add(j)
            val = self.dfs(j, match_node, graph, tracker)
            if val:
                return val

        return False
        