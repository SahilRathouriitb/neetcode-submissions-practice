class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # Graph construction
        graph = dict()
        for k in edges:
            if k[0] not in graph:
                graph[k[0]] = [k[1]]
            else:
                graph[k[0]].append(k[1])

            if k[1] not in graph:
                graph[k[1]] = [k[0]]
            else:
                graph[k[1]].append(k[0])
        

        
        q = deque()
        tracker = set()
        parent = dict()

        q.append((1,-1))
        tracker.add(1)
        loop_edge = None

        while len(q) > 0:
            temp = q.popleft()
    

            for k in graph[temp[0]]:

                if k in tracker and k == temp[1]:
                    continue
                if k in tracker:
                    loop_edge = (temp[0], k)
                    break
                q.append((k, temp[0]))
                tracker.add(k)
                parent[k] = temp[0]

            if loop_edge != None:
                break

                

        # Now we need to backtrack to the common point
        collection = set()
        collection.add((loop_edge[0], loop_edge[1]))
        collection_match = set()
        collection_match.add(loop_edge[0])

        # Parent path for loop_edge[0]
        p1 = loop_edge[0]
        while True:
            if p1 in parent:
                collection.add((p1, parent[p1]))
                collection_match.add(parent[p1])
                p1 = parent[p1]
            else:
                break
        
        # Parent path for loop_edge[1]
        p2 = loop_edge[1]
        while True:
            if p2 in parent:
                collection.add((p2, parent[p2]))
                p2 = parent[p2]
                if p2 in collection_match:
                    break

        # Now we know that the loop starting point is p2
        # So we need to clean all the points from collection above p2
        while p2 in parent:
            collection.remove((p2,parent[p2]))
            p2 = parent[p2]

        print(collection)
        p = len(edges) -1 
        while p >= 0:
            print(edges[p])
            if (edges[p][0], edges[p][1]) in collection or  (edges[p][1], edges[p][0]) in collection:
                return edges[p]
            p -= 1

