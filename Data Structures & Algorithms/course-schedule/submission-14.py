class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = dict()

        for i in prerequisites:

            if i[0] not in graph:

                graph[i[0]] = [i[1]]

                if i[1] not in graph:
                    graph[i[1]] = []

                if i[0] in graph[i[1]]:
                    return False

            else:
                graph[i[0]].append(i[1])
                if i[1] not in graph:
                    graph[i[1]] = []

                if i[0] in graph[i[1]]:
                    return False
        
        record = set()
        for k in graph:
            if k in record:
                continue
            tracker = set()

            val = self.dfs(graph, tracker, record, k)
            if not val:
                return val

        return True


    def dfs(self, graph, tracker, record, k):

        if k in tracker:
            return False
        tracker.add(k)

        if k in record:
            return True

        if len(graph[k]) == 0:
            record.add(k)
            return True
        
        
        for i in graph[k]:
            tracker2 = tracker.copy()
            val2 = self.dfs(graph, tracker2, record, i)
            if not val2:
                return False

        record.add(k)
        return True

