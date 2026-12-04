class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) == 0:
            return True
        graph = dict()
        for i in edges:
            if i[0] not in graph:
                graph[i[0]] = [i[1]]
            elif i[0] in graph:
                graph[i[0]].append(i[1])

            if i[1] not in graph:
                graph[i[1]] = [i[0]]
            elif i[1] in graph:
                graph[i[1]].append(i[0])

        #print(graph)

        tracker = set()
        q = deque()
        node = edges[0][0]

        tracker.add(node)
        q.append((node, -1))
        # queue will have (node, parent node) format
        val = self.bfs(tracker, graph, q)
        if not val:
            return False
        if len(tracker) != len(graph):
            return False

        return True

    def bfs(self, tracker, graph, q):

        while len(q) > 0:

            temp = q.popleft()

            for k in graph[temp[0]]:

                if k in tracker and k == temp[1]:
                    continue

                if k in tracker:
                    return False

                tracker.add(k)
                q.append((k, temp[0]))

        return True
        



        
