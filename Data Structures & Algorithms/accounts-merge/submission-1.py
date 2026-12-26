class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = dict()

        for i in range(len(accounts)):
            if accounts[i][1] not in graph:
                graph[accounts[i][1]] = [accounts[i][0]]

            for s in range(2, len(accounts[i])):
                graph[accounts[i][1]].append(accounts[i][s])
                if accounts[i][s] not in graph:
                    graph[accounts[i][s]] = [accounts[i][0]]
                graph[accounts[i][s]].append(accounts[i][1])



        # Dfs Approach:
        tracker = set()
        output = list()

        for k in graph:
            if k in tracker:
                continue
            
            response = self.dfs(k, graph, tracker, set())
            ok = list(response)
            ok.sort()
            final = [graph[k][0]] + ok
            output.append(final)
        return output


    def dfs(self, k, graph, tracker, response):
        tracker.add(k)
        response.add(k)
        for i in range(1, len(graph[k])):

            if graph[k][i] in tracker:
                continue
            self.dfs(graph[k][i], graph,tracker, response)

        #print(response)
        return response

        