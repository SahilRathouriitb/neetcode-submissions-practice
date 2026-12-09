class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        if n == 1:
            return [0]
        graph = dict()
        for i in edges:

            if i[0] not in graph:
                graph[i[0]] = [i[1]]
            else:
                graph[i[0]].append(i[1])

            if i[1] not in graph:
                graph[i[1]] = [i[0]]
            else:
                graph[i[1]].append(i[0])

        #print(graph)
        store = dict()
        m = n + 1
        for k in graph:
            tracker = set()
            tracker.add(k) # node, parent format
            parent = -1
            depth = self.dfs(tracker, graph, k, parent)
            store[k] = depth
            m = min(m, depth)

        output = []
        for k in store:
            if store[k] == m:
                output.append(k)
            if len(output) == 2:
                break

        return output
    
    def dfs(self, tracker, graph, k, parent):
        local = 0
        for n in graph[k]:
            if n in tracker and n == parent:
                continue
            tracker.add(n)
            local = max(local,self.dfs(tracker, graph, n, k))

        return local + 1
                


    
        