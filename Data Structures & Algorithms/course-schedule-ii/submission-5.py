class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        graph = dict()

        for i in prerequisites:

            if i[0] not in graph:

                graph[i[0]] = [i[1]]

                if i[1] not in graph:
                    graph[i[1]] = []

                if i[0] in graph[i[1]]:
                    return []

            else:
                graph[i[0]].append(i[1])
                if i[1] not in graph:
                    graph[i[1]] = []

                if i[0] in graph[i[1]]:
                    return []
        
        record = set()
        order = []
        for k in graph:
            if k in record:
                continue
            tracker = set()

            val = self.dfs(graph, tracker, record, k, order)
            if not val:
                return []

        for s in range(numCourses):
            if s not in record:
                order.append(s)
        return order


    def dfs(self, graph, tracker, record, k, order):

        if k in tracker:
            return False
        tracker.add(k)

        if k in record:
            return True

        if len(graph[k]) == 0:
            order.append(k)
            record.add(k)
            return True
        
        
        for i in graph[k]:
            val2 = self.dfs(graph, tracker, record, i, order)
            tracker.remove(i)
            if not val2:
                return False

        order.append(k)
        record.add(k)
        return True


        