class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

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
        # We will apply bfs to find out the number of components

        tracker = set()
        q = deque()
        count = 0

        for k in graph:
            if k not in tracker:
                count += 1
                q.append(k)
                tracker.add(k)
                self.bfs(q, tracker, graph)
        count += n - len(graph)
        return count

    def bfs(self, q, tracker, graph):

        while len(q) > 0:
            temp = q.popleft()
            for k in graph[temp]:
                if k in tracker:
                    continue
                tracker.add(k)
                q.append(k)
            
        



        
        




        